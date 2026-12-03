import argparse

from django.core.management.base import BaseCommand

from hfurb_scripts.move_guests_to_requested_ars import move_guests_to_requested_ars


class Command(BaseCommand):
    help = (
        "Moves guests listed in the manual data imports bucket from their current "
        "accommodation request to the requested one (dry run by default)"
    )

    def add_arguments(self, parser):
        parser.add_argument(
            "--dry-run",
            action=argparse.BooleanOptionalAction,
            default=True,
            help="Run without saving changes (default: True).",
        )

    def handle(self, *args, **options):
        move_guests_to_requested_ars(options["dry_run"])
