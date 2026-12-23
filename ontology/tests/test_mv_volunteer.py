from datetime import date

from freezegun import freeze_time

from ontology.models import MvVolunteer
from ontology.tests.factories import MvVolunteerFactory
from test_utils.base import BaseTestCase


class MvVolunteerTestCase(BaseTestCase):
    def test_should_auto_generate_id_with_correct_format_on_save(self):
        sponsor = MvVolunteer.objects.create(is_editable=True)
        sponsor.save()

        sponsor.refresh_from_db()

        self.assertRegex(
            sponsor.pk,
            r"^sponsor-[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}$",
        )

    def test_display_link_data_creates_correct_title(self):
        sponsor = MvVolunteerFactory(
            first_name="Test", last_name="Sponsor", email="abc@example.com"
        )

        data = sponsor.display_link_data(None, None)

        self.assertEqual(data.title, "Test Sponsor (abc@example.com)")

    def test_display_link_data_with_email_but_no_name_creates_correct_title(self):
        sponsor = MvVolunteerFactory(email="abc@example.com")

        data = sponsor.display_link_data(None, None)

        self.assertEqual(data.title, "Unknown (abc@example.com)")

    def test_mv_volunteer_factory_does_not_create_archived_record(self):
        sponsor = MvVolunteerFactory()

        self.assertFalse(sponsor.is_archived)
        self.assertIsNone(sponsor.archived_at)

    @freeze_time("2026-06-15")
    def test_age_is_derived_from_date_of_birth(self):
        sponsor = MvVolunteerFactory(date_of_birth=date(2000, 7, 1))

        self.assertEqual(sponsor.age, 25)

    def test_age_is_none_when_date_of_birth_is_missing(self):
        sponsor = MvVolunteerFactory(date_of_birth=None)

        self.assertIsNone(sponsor.age)
