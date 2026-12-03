import csv
import logging
import os
import sys
from collections import defaultdict
from pathlib import Path
from typing import NamedTuple

import django
from django.conf import settings
from django.db import transaction
from django.utils import timezone
from dotenv import load_dotenv

from ontology.models import MvAccommodationRequest, MvInteraction, MvPerson
from webapp.s3 import get_s3_client

BASE_DIR = Path(__file__).resolve().parent.parent.parent
sys.path.insert(0, str(BASE_DIR))

# Load environment variables from .env file
load_dotenv(BASE_DIR / ".env")

os.environ.setdefault("DJANGO_SETTINGS_MODULE", "case_management.settings")
django.setup()

logger = logging.getLogger(__name__)


RECORDS_BUCKET_NAME = settings.MANUAL_DATA_IMPORTS_S3_BUCKET_NAME

FILE_KEY = "guests_to_move_to_requested_ars.csv"
AUTHOR = "move_guests_to_requested_ars_job"

CLOSED_STATUSES_THAT_CANNOT_RECEIVE_GUESTS = (
    MvAccommodationRequest.ChecksStatus.CLOSED_DUPLICATE,
    MvAccommodationRequest.ChecksStatus.CANCELLED,
    MvAccommodationRequest.ChecksStatus.CLOSED_EMPTY,
)


# Reasons a guest is not moved
NOT_FOUND = "it was not found"
ARCHIVED = "it is archived"
ALREADY_ON_TARGET = "it is already on the target accommodation request"
NOT_ON_CURRENT_AR = "it is not on the current accommodation request in the file"
CURRENT_AR_NOT_FOUND = "the current accommodation request was not found"
TARGET_NOT_FOUND = "the target accommodation request was not found"
TARGET_CLOSED = "the target accommodation request is closed"
FAILED = "it failed to move"


class GuestMove(NamedTuple):
    guest_id: str
    current_ar_id: str
    target_ar_id: str


def read_csv_rows(file_key: str) -> list[dict[str, str]]:
    response = get_s3_client().get_object(Bucket=RECORDS_BUCKET_NAME, Key=file_key)
    lines = response["Body"].read().decode("utf-8-sig").splitlines()
    return list(csv.DictReader(lines))


def get_guest_moves_to_process() -> list[GuestMove]:
    return [
        GuestMove(
            guest_id=row["guest_id"].strip(),
            current_ar_id=row["current_ar_id"].strip(),
            target_ar_id=row["target_ar_id"].strip(),
        )
        for row in read_csv_rows(FILE_KEY)
    ]


def get_reason_not_to_move_guest(
    guest: MvPerson,
    current_ar: MvAccommodationRequest,
    target_ar: MvAccommodationRequest,
) -> str | None:
    if guest.is_archived:
        return ARCHIVED

    guest_ar = guest.get_accommodation_request()

    if guest_ar == target_ar:
        return ALREADY_ON_TARGET

    if guest_ar != current_ar:
        return NOT_ON_CURRENT_AR

    if target_ar.checks_status in CLOSED_STATUSES_THAT_CANNOT_RECEIVE_GUESTS:
        return TARGET_CLOSED

    return None


def refresh_guest_details(
    accommodation_request: MvAccommodationRequest, person_ids: list[str]
) -> None:
    accommodation_request.person_id = person_ids
    accommodation_request.update_number_of_people()
    accommodation_request.update_primary_contact(
        accommodation_request.get_primary_contact_person()
    )
    accommodation_request.update_is_uam()
    accommodation_request.last_modified_at = timezone.now()
    accommodation_request.last_modified_by = AUTHOR
    accommodation_request.update_title()
    accommodation_request.save()


def refresh_checks_status(
    current_ar: MvAccommodationRequest, target_ar: MvAccommodationRequest
) -> None:
    target_ar.update_checks_status(
        target_ar.determine_checks_status_from_linked_objects(), author=AUTHOR
    )

    if current_ar.is_empty_group and current_ar.checks_status not in (
        MvAccommodationRequest.ChecksStatus.CLOSED_DUPLICATE,
        MvAccommodationRequest.ChecksStatus.CANCELLED,
    ):
        current_ar.update_checks_status(
            MvAccommodationRequest.ChecksStatus.CLOSED_EMPTY, author=AUTHOR
        )
    else:
        current_ar.update_checks_status(
            current_ar.determine_checks_status_from_linked_objects(), author=AUTHOR
        )


def move_guest_between_ars(
    guest: MvPerson,
    current_ar: MvAccommodationRequest,
    target_ar: MvAccommodationRequest,
) -> None:
    guest.accommodation_request = target_ar
    guest.save()

    target_person_ids = list(target_ar.person_id or [])
    if guest.id not in target_person_ids:
        target_person_ids.append(guest.id)
    refresh_guest_details(target_ar, target_person_ids)

    refresh_guest_details(
        current_ar,
        [
            person_id
            for person_id in current_ar.person_id or []
            if person_id != guest.id
        ],
    )

    refresh_checks_status(current_ar, target_ar)

    create_guest_moved_interaction(
        current_ar,
        f"{guest.get_full_name()} was moved to {target_ar.id}.",
    )
    create_guest_moved_interaction(
        target_ar,
        f"{guest.get_full_name()} was moved to this accommodation request "
        f"from {current_ar.id}.",
    )


def create_guest_moved_interaction(
    accommodation_request: MvAccommodationRequest, notes: str
) -> None:
    MvInteraction.create_interaction(
        interaction_contact=MvInteraction.InteractionContact.GUEST_RECORD_MOVED,
        interaction_type=MvInteraction.InteractionContact.GUEST_RECORD_MOVED,
        linked_accommodation_request=accommodation_request,
        created_by=None,
        title=MvInteraction.InteractionContact.GUEST_RECORD_MOVED,
        interaction_notes=notes,
    )


def move_guest(guest: MvPerson, guest_move: GuestMove, dry_run: bool) -> str | None:
    try:
        # Loaded per guest, as moving an earlier guest in the file can change them
        current_ar = MvAccommodationRequest.objects.filter(
            id=guest_move.current_ar_id
        ).first()
        if current_ar is None:
            return CURRENT_AR_NOT_FOUND

        target_ar = MvAccommodationRequest.objects.filter(
            id=guest_move.target_ar_id
        ).first()
        if target_ar is None:
            return TARGET_NOT_FOUND

        reason_not_to_move = get_reason_not_to_move_guest(guest, current_ar, target_ar)
        if reason_not_to_move:
            return reason_not_to_move

        with transaction.atomic():
            move_guest_between_ars(guest, current_ar, target_ar)
            if dry_run:
                transaction.set_rollback(True)

        logger.info(
            "%s Guest %s from AccommodationRequest %s to %s",
            "Would move" if dry_run else "Moved",
            guest.id,
            current_ar.id,
            target_ar.id,
        )
    except Exception as exc:
        logger.warning("Failed to move Guest %s: %s", guest.id, type(exc).__name__)
        return FAILED

    return None


def log_summary(
    moved_count: int, not_moved: dict[str, list[str]], dry_run: bool
) -> None:
    logger.info(
        "Guests with dry_run=%s: %s moved, %s not moved",
        dry_run,
        moved_count,
        sum(len(ids) for ids in not_moved.values()),
    )
    for reason, ids in not_moved.items():
        logger.info("%s not moved as %s: %s", len(ids), reason, ", ".join(ids))


def process_guest_moves(guest_moves: list[GuestMove], dry_run: bool) -> None:
    moved_count = 0
    not_moved: dict[str, list[str]] = defaultdict(list)

    guests = MvPerson.objects_including_archived.in_bulk(
        [guest_move.guest_id for guest_move in guest_moves]
    )

    for guest_move in guest_moves:
        guest = guests.get(guest_move.guest_id)
        reason_not_to_move: str | None
        if guest is None:
            reason_not_to_move = NOT_FOUND
        else:
            reason_not_to_move = move_guest(guest, guest_move, dry_run)

        if reason_not_to_move:
            logger.info(
                "Not moving Guest %s as %s", guest_move.guest_id, reason_not_to_move
            )
            not_moved[reason_not_to_move].append(guest_move.guest_id)
        else:
            moved_count += 1

    log_summary(moved_count, not_moved, dry_run)


def move_guests_to_requested_ars(dry_run: bool = True) -> None:
    logger.info("Start move_guests_to_requested_ars with dry_run=%s", dry_run)

    process_guest_moves(get_guest_moves_to_process(), dry_run)

    logger.info("End move_guests_to_requested_ars with dry_run=%s", dry_run)
