from datetime import date

from freezegun import freeze_time

from ontology.tests.base import LocalAuthorityBaseTestCaseMixin
from ontology.tests.factories import (
    MvAccommodationRequestFactory,
    MvGroupFactory,
    MvPersonFactory,
)


class MvPersonTest(LocalAuthorityBaseTestCaseMixin):
    def test_person_with_correct_old_group_foreign_key_works(self):
        MvGroupFactory(id="Group-123")
        person = MvPersonFactory(
            old_group_id="Group-123",
        )

        # Doesn't raise error
        self.assertEqual(person.old_group_id, "Group-123")

    def test_old_group_with_nonexistent_value_doesnt_raise_error(self):
        # Won't raise Key constraint exception
        person = MvPersonFactory(old_group_id="nonexistent_old_group_id")

        self.assertEqual(person.old_group_id, "nonexistent_old_group_id")

    def test_person_with_correct_ar_key_works(self):
        MvAccommodationRequestFactory(id="AR-123")
        person = MvPersonFactory(accommodation_request_id="AR-123")

        # Doesn't raise error
        self.assertEqual(person.accommodation_request_id, "AR-123")

    def test_accommodation_request_id_with_nonexistent_value_wont_error(self):
        # Won't raise Key constraint exception
        person = MvPersonFactory(
            accommodation_request=None,  # prevent factory from auto-creating AR
            accommodation_request_id="nonexistent_id",
        )

        self.assertEqual(person.accommodation_request_id, "nonexistent_id")

    def test_get_accommodation_request_returns_ar(self):
        ar = MvAccommodationRequestFactory(id="AR-123")
        person = MvPersonFactory(accommodation_request=ar)

        self.assertEqual(person.get_accommodation_request(), ar)

    def test_get_accommodation_request_returns_none_if_no_ar_id(self):
        person = MvPersonFactory(accommodation_request=None)

        self.assertIsNone(person.get_accommodation_request())

    def test_get_accommodation_request_returns_none_if_broken_ar_id(self):
        person = MvPersonFactory(
            accommodation_request=None,  # prevent factory from auto-creating AR
            accommodation_request_id="nonexistent_id",
        )

        self.assertIsNone(person.get_accommodation_request())

    def test_ar_request_restrict_for_user_fetchs_ar_from_correct_la(self):
        ar = MvAccommodationRequestFactory(
            id="AR-123",
            ltla_name=[self.ltla_one_a_name],
            utla_name=[self.utla_one_name],
        )

        person = MvPersonFactory(accommodation_request=ar)

        restricted_ar = person.accommodation_request_restrict_for_user(
            self.ltla_one_a_user
        )

        self.assertEqual(restricted_ar, ar)

    def test_ar_restrict_for_user_wont_fetch_record_from_different_la(self):
        ar = MvAccommodationRequestFactory(
            id="AR-123",
            ltla_name=[self.ltla_two_a_name],
            utla_name=[self.utla_two_name],
        )

        person = MvPersonFactory(accommodation_request=ar)

        restricted_ar = person.accommodation_request_restrict_for_user(
            self.ltla_one_a_user
        )

        self.assertEqual(restricted_ar, None)

    def test_ar_restrict_for_user_with_broken_ar_id_wont_500(self):
        person = MvPersonFactory(
            accommodation_request=None, accommodation_request_id="nonexistent_id"
        )

        restricted_ar = person.accommodation_request_restrict_for_user(
            self.ltla_user_dev
        )

        self.assertEqual(restricted_ar, None)

    def test_get_page_title_without_ar_wont_500(self):
        person = MvPersonFactory(
            first_name="John",
            last_name="Doe",
            accommodation_request=None,  # prevent factory from auto-creating AR
            accommodation_request_id="nonexistent_id",
        )

        title = person.get_page_title()

        self.assertEqual(title, "John Doe")

    def test_display_link_data_creates_correct_title(self):
        person = MvPersonFactory(
            first_name="First", last_name="Last", email=["abc@example.com"]
        )

        data = person.display_link_data(None, None)

        self.assertEqual(data.title, "First Last (abc@example.com)")

    def test_display_link_data_with_email_but_no_name_creates_correct_title(self):
        person = MvPersonFactory(email=["abc@example.com"])

        data = person.display_link_data(None, None)

        self.assertEqual(data.title, "Unknown (abc@example.com)")

    def test_mv_person_factory_does_not_create_archived_record(self):
        sponsor = MvPersonFactory()

        self.assertFalse(sponsor.is_archived)
        self.assertIsNone(sponsor.archived_at)

    def test_get_group_returns_group(self):
        group = MvGroupFactory(id="Group-123")
        person = MvPersonFactory(group=group)

        self.assertEqual(person.get_group(), group)

    def test_get_group_returns_none_if_no_group_id(self):
        person = MvPersonFactory(group=None)

        self.assertIsNone(person.get_group())

    def test_update_primary_contact_on_linked_objects_with_no_group(self):
        ar = MvAccommodationRequestFactory(id="AR-without-group")
        person = MvPersonFactory(
            first_name="Alison",
            last_name="Jones",
            date_of_birth=date(1990, 1, 1),
            group=None,
            accommodation_request=ar,
        )
        ar.person_id = [person.id]
        ar.save()

        person.update_primary_contact_on_linked_objects()

        ar.refresh_from_db()
        self.assertEqual("Alison", ar.primary_contact_first_name)
        self.assertEqual("Jones", ar.primary_contact_last_name)

    def test_update_primary_contact_on_linked_objects_with_no_accommodation_request(
        self,
    ):
        group = MvGroupFactory(id="Group-without-ar")
        person = MvPersonFactory(
            first_name="Bob",
            last_name="Smith",
            date_of_birth=date(1980, 1, 1),
            group=group,
            accommodation_request=None,
        )

        person.update_primary_contact_on_linked_objects()

        group.refresh_from_db()
        self.assertEqual("Bob", group.primary_contact_first_name)
        self.assertEqual("Smith", group.primary_contact_last_name)
        self.assertEqual(1, group.number_of_people_in_group)

    def test_update_primary_contact_on_linked_objects_updates_group_and_ar(self):
        group = MvGroupFactory(id="Group-with-ar")
        ar = MvAccommodationRequestFactory(id="AR-with-group")
        person = MvPersonFactory(
            first_name="Chidi",
            last_name="Okafor",
            date_of_birth=date(1975, 1, 1),
            group=group,
            accommodation_request=ar,
        )
        ar.person_id = [person.id]
        ar.save()

        person.update_primary_contact_on_linked_objects()

        group.refresh_from_db()
        ar.refresh_from_db()
        self.assertEqual("Chidi", group.primary_contact_first_name)
        self.assertEqual(1, group.number_of_people_in_group)
        self.assertEqual("Chidi", ar.primary_contact_first_name)
        self.assertEqual("Okafor", ar.primary_contact_last_name)

    @freeze_time("2026-06-15")
    def test_age_is_derived_from_date_of_birth(self):
        person = MvPersonFactory(date_of_birth=date(2000, 7, 1))

        self.assertEqual(person.age, 25)

    def test_age_is_none_when_date_of_birth_is_missing(self):
        person = MvPersonFactory(date_of_birth=None)

        self.assertIsNone(person.age)
