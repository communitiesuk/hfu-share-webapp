import os
from datetime import date
from unittest import mock

import boto3
from django.conf import settings
from django.db import DatabaseError
from moto import mock_aws

from hfurb_scripts.move_guests_to_requested_ars import (
    ALREADY_ON_TARGET,
    ARCHIVED,
    AUTHOR,
    CURRENT_AR_NOT_FOUND,
    FAILED,
    NOT_FOUND,
    NOT_ON_CURRENT_AR,
    TARGET_CLOSED,
    TARGET_NOT_FOUND,
    GuestMove,
    get_guest_moves_to_process,
    move_guests_to_requested_ars,
)
from hfurb_scripts.tests.base import BaseScriptTestCaseWithSession
from ontology.models import MvAccommodationRequest, MvInteraction, MvPerson
from ontology.tests.factories import MvAccommodationRequestFactory, MvPersonFactory

LOGGER_NAME = "hfurb_scripts.move_guests_to_requested_ars"

GET_GUEST_MOVES = (
    "hfurb_scripts.move_guests_to_requested_ars.get_guest_moves_to_process"
)

MOVE = GuestMove(
    guest_id="moving-guest", current_ar_id="current-ar", target_ar_id="target-ar"
)


class MoveGuestsToRequestedArsTestCase(BaseScriptTestCaseWithSession):
    def setUp(self):
        super().setUp()

        self.current = MvAccommodationRequestFactory(
            id="current-ar",
            person_id=["moving-guest"],
            number_of_people=1,
            checks_status=MvAccommodationRequest.ChecksStatus.CLOSED_EMPTY,
        )
        self.target = MvAccommodationRequestFactory(
            id="target-ar",
            person_id=[],
            number_of_people=0,
            checks_status=MvAccommodationRequest.ChecksStatus.CHECKS_REQUIRED,
        )
        self.guest = MvPersonFactory(
            id="moving-guest",
            accommodation_request=self.current,
            first_name="Moving",
            last_name="Guest",
            date_of_birth=date(1980, 1, 1),
        )

    def run_script(self, dry_run=False):
        with self.assertLogs(LOGGER_NAME, level="INFO") as logs:
            move_guests_to_requested_ars(dry_run=dry_run)
        return "\n".join(logs.output)

    def assert_not_moved(self, reason):
        output = self.run_script()

        self.assertIn(f"Not moving Guest moving-guest as {reason}", output)
        self.target.refresh_from_db()
        self.assertEqual([], self.target.person_id)


@mock.patch(GET_GUEST_MOVES, return_value=[MOVE])
class TestMovesGuest(MoveGuestsToRequestedArsTestCase):
    def test_moves_only_guest_and_closes_current_ar_as_empty(self, get_guest_moves):
        MvPersonFactory(
            id="existing-guest",
            accommodation_request=self.target,
            first_name="Existing",
            last_name="Guest",
            date_of_birth=date(1990, 1, 1),
        )
        self.target.person_id = ["existing-guest"]
        self.target.number_of_people = 1
        self.target.save()

        output = self.run_script()

        self.target.refresh_from_db()
        self.assertEqual(["existing-guest", "moving-guest"], self.target.person_id)
        self.assertEqual(2, self.target.number_of_people)
        self.assertEqual("Moving", self.target.primary_contact_first_name)
        self.assertEqual("Moving Guest and 1 other", self.target.title)

        self.guest.refresh_from_db()
        self.assertEqual(self.target, self.guest.get_accommodation_request())

        self.current.refresh_from_db()
        self.assertEqual([], self.current.person_id)
        self.assertEqual(0, self.current.number_of_people)
        self.assertEqual("Empty group", self.current.title)
        self.assertEqual(
            MvAccommodationRequest.ChecksStatus.CLOSED_EMPTY,
            self.current.checks_status,
        )

        self.assertIn(
            "Moved Guest moving-guest from AccommodationRequest current-ar "
            "to target-ar",
            output,
        )

    def test_closes_current_ar_as_empty_even_if_it_had_left_the_programme(
        self, get_guest_moves
    ):
        self.current.checks_status = (
            MvAccommodationRequest.ChecksStatus.CLOSED_LEFT_PROGRAMME
        )
        self.current.save()

        self.run_script()

        self.current.refresh_from_db()
        self.assertEqual(
            MvAccommodationRequest.ChecksStatus.CLOSED_EMPTY,
            self.current.checks_status,
        )

    def test_keeps_closed_duplicate_status_on_emptied_current_ar(self, get_guest_moves):
        self.current.checks_status = (
            MvAccommodationRequest.ChecksStatus.CLOSED_DUPLICATE
        )
        self.current.save()

        self.run_script()

        self.current.refresh_from_db()
        self.assertEqual([], self.current.person_id)
        self.assertEqual(
            MvAccommodationRequest.ChecksStatus.CLOSED_DUPLICATE,
            self.current.checks_status,
        )

    def test_keeps_cancelled_status_on_emptied_current_ar(self, get_guest_moves):
        self.current.checks_status = MvAccommodationRequest.ChecksStatus.CANCELLED
        self.current.save()

        self.run_script()

        self.current.refresh_from_db()
        self.assertEqual([], self.current.person_id)
        self.assertEqual(
            MvAccommodationRequest.ChecksStatus.CANCELLED,
            self.current.checks_status,
        )

    def test_leaves_other_guests_on_current_ar(self, get_guest_moves):
        MvPersonFactory(
            id="staying-guest",
            accommodation_request=self.current,
            first_name="Staying",
            last_name="Guest",
            date_of_birth=date(2000, 1, 1),
        )
        self.current.person_id = ["moving-guest", "staying-guest"]
        self.current.number_of_people = 2
        self.current.checks_status = (
            MvAccommodationRequest.ChecksStatus.CLOSED_LEFT_PROGRAMME
        )
        self.current.save()

        self.run_script()

        self.current.refresh_from_db()
        self.assertEqual(["staying-guest"], self.current.person_id)
        self.assertEqual(1, self.current.number_of_people)
        self.assertEqual("Staying", self.current.primary_contact_first_name)
        self.assertEqual("Staying Guest", self.current.title)
        self.assertEqual(
            MvAccommodationRequest.ChecksStatus.CLOSED_LEFT_PROGRAMME,
            self.current.checks_status,
        )

    def test_moves_guests_from_the_same_ar_one_after_another(self, get_guest_moves):
        MvPersonFactory(id="second-guest", accommodation_request=self.current)
        self.current.person_id = ["moving-guest", "second-guest"]
        self.current.number_of_people = 2
        self.current.save()
        get_guest_moves.return_value = [
            MOVE,
            GuestMove(
                guest_id="second-guest",
                current_ar_id="current-ar",
                target_ar_id="target-ar",
            ),
        ]

        self.run_script()

        self.target.refresh_from_db()
        self.assertEqual(["moving-guest", "second-guest"], self.target.person_id)
        self.current.refresh_from_db()
        self.assertEqual([], self.current.person_id)

    def test_recalculates_checks_status_of_both_ars(self, get_guest_moves):
        MvPersonFactory(id="staying-guest", accommodation_request=self.current)
        self.current.person_id = ["moving-guest", "staying-guest"]
        self.current.checks_status = (
            MvAccommodationRequest.ChecksStatus.CHECKS_COMPLETED
        )
        self.current.save()
        self.target.checks_status = MvAccommodationRequest.ChecksStatus.CHECKS_COMPLETED
        self.target.save()

        self.run_script()

        self.target.refresh_from_db()
        self.assertEqual(
            MvAccommodationRequest.ChecksStatus.CHECKS_REQUIRED,
            self.target.checks_status,
        )
        self.current.refresh_from_db()
        self.assertEqual(
            MvAccommodationRequest.ChecksStatus.CHECKS_REQUIRED,
            self.current.checks_status,
        )

    def test_target_that_has_left_the_programme_keeps_its_status(self, get_guest_moves):
        self.target.checks_status = (
            MvAccommodationRequest.ChecksStatus.CLOSED_LEFT_PROGRAMME
        )
        self.target.save()

        self.run_script()

        self.target.refresh_from_db()
        self.assertEqual(["moving-guest"], self.target.person_id)
        self.assertEqual(
            MvAccommodationRequest.ChecksStatus.CLOSED_LEFT_PROGRAMME,
            self.target.checks_status,
        )

    def test_records_the_job_as_the_author_and_marks_records_as_edited_in_app(
        self, get_guest_moves
    ):
        MvAccommodationRequest.objects.update(edited_in_app=False)
        MvPerson.objects.update(edited_in_app=False)

        self.run_script()

        self.current.refresh_from_db()
        self.assertEqual(AUTHOR, self.current.last_modified_by)
        self.assertTrue(self.current.edited_in_app)
        self.target.refresh_from_db()
        self.assertEqual(AUTHOR, self.target.last_modified_by)
        self.assertTrue(self.target.edited_in_app)
        self.guest.refresh_from_db()
        self.assertTrue(self.guest.edited_in_app)

    def test_dry_run_changes_nothing(self, get_guest_moves):
        output = self.run_script(dry_run=True)

        self.assertIn("Would move Guest moving-guest", output)
        self.target.refresh_from_db()
        self.assertEqual([], self.target.person_id)
        self.current.refresh_from_db()
        self.assertEqual(["moving-guest"], self.current.person_id)
        self.guest.refresh_from_db()
        self.assertEqual(self.current, self.guest.get_accommodation_request())
        self.assertFalse(MvInteraction.objects.exists())

    def test_adds_a_guest_moved_interaction_to_both_ars(self, get_guest_moves):
        self.run_script()

        current_interaction = MvInteraction.objects.get(
            linked_accommodation_request=self.current
        )
        self.assertEqual("Guest record moved", current_interaction.title)
        self.assertEqual("Guest record moved", current_interaction.interaction_contact)
        self.assertIsNone(current_interaction.created_by)
        self.assertEqual(
            "Moving Guest was moved to target-ar.",
            current_interaction.interaction_notes,
        )

        target_interaction = MvInteraction.objects.get(
            linked_accommodation_request=self.target
        )
        self.assertEqual("Guest record moved", target_interaction.title)
        self.assertEqual(
            "Moving Guest was moved to this accommodation request from current-ar.",
            target_interaction.interaction_notes,
        )

    def test_logs_a_summary(self, get_guest_moves):
        get_guest_moves.return_value = [
            MOVE,
            GuestMove(guest_id="unknown", current_ar_id="x", target_ar_id="y"),
        ]

        output = self.run_script()

        self.assertIn("Guests with dry_run=False: 1 moved, 1 not moved", output)
        self.assertIn(f"1 not moved as {NOT_FOUND}: unknown", output)


@mock.patch(GET_GUEST_MOVES, return_value=[MOVE])
class TestSkipsGuest(MoveGuestsToRequestedArsTestCase):
    def test_skips_unknown_guest(self, get_guest_moves):
        get_guest_moves.return_value = [
            GuestMove(
                guest_id="unknown", current_ar_id="current-ar", target_ar_id="target-ar"
            )
        ]

        output = self.run_script()

        self.assertIn(f"Not moving Guest unknown as {NOT_FOUND}", output)

    def test_skips_archived_guest(self, get_guest_moves):
        MvPerson.objects.filter(id="moving-guest").update(is_archived=True)

        self.assert_not_moved(ARCHIVED)

    def test_skips_guest_already_on_target(self, get_guest_moves):
        MvPerson.objects.filter(id="moving-guest").update(
            accommodation_request=self.target
        )

        output = self.run_script()

        self.assertIn(f"Not moving Guest moving-guest as {ALREADY_ON_TARGET}", output)

    def test_skips_guest_not_on_the_current_ar_in_the_file(self, get_guest_moves):
        MvAccommodationRequestFactory(id="other-ar")
        get_guest_moves.return_value = [
            GuestMove(
                guest_id="moving-guest",
                current_ar_id="other-ar",
                target_ar_id="target-ar",
            )
        ]

        self.assert_not_moved(NOT_ON_CURRENT_AR)

    def test_skips_guest_whose_current_ar_does_not_exist(self, get_guest_moves):
        get_guest_moves.return_value = [
            GuestMove(
                guest_id="moving-guest",
                current_ar_id="missing",
                target_ar_id="target-ar",
            )
        ]

        self.assert_not_moved(CURRENT_AR_NOT_FOUND)

    def test_skips_unknown_target(self, get_guest_moves):
        get_guest_moves.return_value = [
            GuestMove(
                guest_id="moving-guest",
                current_ar_id="current-ar",
                target_ar_id="missing",
            )
        ]

        output = self.run_script()

        self.assertIn(f"Not moving Guest moving-guest as {TARGET_NOT_FOUND}", output)

    def test_skips_closed_target(self, get_guest_moves):
        for status in [
            MvAccommodationRequest.ChecksStatus.CLOSED_EMPTY,
            MvAccommodationRequest.ChecksStatus.CLOSED_DUPLICATE,
            MvAccommodationRequest.ChecksStatus.CANCELLED,
        ]:
            with self.subTest(status=status):
                self.target.checks_status = status
                self.target.save()

                self.assert_not_moved(TARGET_CLOSED)

    def test_rolls_back_a_move_that_fails(self, get_guest_moves):
        with mock.patch(
            "hfurb_scripts.move_guests_to_requested_ars.refresh_checks_status",
            side_effect=DatabaseError,
        ):
            self.assert_not_moved(FAILED)

        self.current.refresh_from_db()
        self.assertEqual(["moving-guest"], self.current.person_id)
        self.guest.refresh_from_db()
        self.assertEqual(self.current, self.guest.get_accommodation_request())


class TestGetGuestMovesToProcess(BaseScriptTestCaseWithSession):
    @mock.patch.dict(
        os.environ, {"AWS_ENDPOINT_URL": "https://s3.eu-west-2.amazonaws.com"}
    )
    @mock_aws
    def test_reads_the_file_from_s3(self):
        s3 = boto3.client("s3", region_name="eu-west-2")
        s3.create_bucket(
            Bucket=settings.MANUAL_DATA_IMPORTS_S3_BUCKET_NAME,
            CreateBucketConfiguration={"LocationConstraint": "eu-west-2"},
        )
        s3.put_object(
            Bucket=settings.MANUAL_DATA_IMPORTS_S3_BUCKET_NAME,
            Key="guests_to_move_to_requested_ars.csv",
            Body="guest_id,current_ar_id,target_ar_id\nguest-1,ar-1,ar-2\n",
        )

        self.assertEqual(
            [GuestMove(guest_id="guest-1", current_ar_id="ar-1", target_ar_id="ar-2")],
            get_guest_moves_to_process(),
        )
