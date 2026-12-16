from datetime import date
from unittest import mock

from django.db import DatabaseError

from accounts.tests.factories import UserFactory
from ontology.models import MvInteraction
from ontology.models.MvAccommodationRequest import MvAccommodationRequest
from ontology.tests.factories import (
    MvAccommodationRequestFactory,
    MvPersonFactory,
)
from test_utils.base import BaseTestCase


class MvAccommodationRequestRebuildTitleTest(BaseTestCase):
    def setUp(self):
        super().setUp()
        self.author = UserFactory()

        # Eldest person is the primary contact (sorted by date of birth).
        self.primary = MvPersonFactory(
            first_name="Alice",
            last_name="Smith",
            date_of_birth=date(1980, 1, 1),
        )
        self.other = MvPersonFactory(
            first_name="Bob",
            last_name="Jones",
            date_of_birth=date(2000, 1, 1),
        )

    def _interactions_for(self, ar):
        return MvInteraction.objects.filter(linked_accommodation_request=ar)

    def test_number_of_people_wrong_primary_contact_right(self):
        """Only the number of people is stale; the primary contact is correct."""
        ar = MvAccommodationRequestFactory(
            person_id=[self.primary.id, self.other.id],
            number_of_people=5,  # wrong: there are 2 people
            primary_contact_first_name="Alice",
            primary_contact_last_name="Smith",
            title="Stale title",
        )

        result = ar.update_stale_attributes_and_rebuild_title(self.author)

        self.assertTrue(result)

        ar.refresh_from_db()
        self.assertEqual(2, ar.number_of_people)
        self.assertEqual("Alice", ar.primary_contact_first_name)
        self.assertEqual("Smith", ar.primary_contact_last_name)
        self.assertEqual("Alice Smith and 1 other", ar.title)

        interactions = self._interactions_for(ar)
        self.assertEqual(1, interactions.count())
        interaction = interactions.get()
        self.assertEqual(
            MvInteraction.InteractionContact.REBUILD_ACCOMMODATION_REQUEST_TITLE,
            interaction.interaction_contact,
        )
        self.assertEqual(self.author, interaction.created_by)
        # Notes record both the previous and the rebuilt title.
        self.assertIn("was Stale title", interaction.interaction_notes)
        self.assertIn("now Alice Smith and 1 other", interaction.interaction_notes)

    def test_primary_contact_wrong_number_of_people_right(self):
        """Only the primary contact is stale; the number of people is correct."""
        ar = MvAccommodationRequestFactory(
            person_id=[self.primary.id],
            number_of_people=1,  # correct
            primary_contact_first_name="Wrong",
            primary_contact_last_name="Name",
        )

        result = ar.update_stale_attributes_and_rebuild_title(self.author)

        self.assertTrue(result)

        ar.refresh_from_db()
        self.assertEqual(1, ar.number_of_people)
        self.assertEqual("Alice", ar.primary_contact_first_name)
        self.assertEqual("Smith", ar.primary_contact_last_name)
        self.assertEqual("Alice Smith", ar.title)

        self.assertEqual(1, self._interactions_for(ar).count())

    def test_both_number_of_people_and_primary_contact_wrong(self):
        """Both the number of people and the primary contact need updating."""
        ar = MvAccommodationRequestFactory(
            person_id=[self.primary.id, self.other.id],
            number_of_people=9,  # wrong
            primary_contact_first_name="Wrong",
            primary_contact_last_name="Name",
        )

        result = ar.update_stale_attributes_and_rebuild_title(self.author)

        self.assertTrue(result)

        ar.refresh_from_db()
        self.assertEqual(2, ar.number_of_people)
        self.assertEqual("Alice", ar.primary_contact_first_name)
        self.assertEqual("Smith", ar.primary_contact_last_name)
        self.assertEqual("Alice Smith and 1 other", ar.title)

        self.assertEqual(1, self._interactions_for(ar).count())

    def test_title_wrong_but_number_and_contact_right_still_rebuilds_title(self):
        """The number of people and primary contact are correct, but the stored
        title is stale. The title must still be rebuilt and an interaction
        recorded."""
        ar = MvAccommodationRequestFactory(
            person_id=[self.primary.id],
            number_of_people=1,  # correct
            primary_contact_first_name="Alice",  # correct
            primary_contact_last_name="Smith",  # correct
            title="Totally wrong title",  # stale: does not match the rebuilt title
        )

        result = ar.update_stale_attributes_and_rebuild_title(self.author)

        self.assertTrue(result)

        ar.refresh_from_db()
        # Number and contact untouched, but the title is corrected.
        self.assertEqual(1, ar.number_of_people)
        self.assertEqual("Alice", ar.primary_contact_first_name)
        self.assertEqual("Smith", ar.primary_contact_last_name)
        self.assertEqual("Alice Smith", ar.title)

        interactions = self._interactions_for(ar)
        self.assertEqual(1, interactions.count())
        interaction = interactions.get()
        self.assertEqual(
            MvInteraction.InteractionContact.REBUILD_ACCOMMODATION_REQUEST_TITLE,
            interaction.interaction_contact,
        )
        self.assertIn("was Totally wrong title", interaction.interaction_notes)
        self.assertIn("now Alice Smith", interaction.interaction_notes)

    def test_contact_change_that_leaves_title_unchanged_persists_without_interaction(
        self,
    ):
        """A non-title contact change is persisted but raises no interaction."""
        contact = MvPersonFactory(
            first_name="Alice",
            last_name="Smith",
            date_of_birth=date(1980, 1, 1),
            phone=["+44 7700 900 000"],
        )
        ar = MvAccommodationRequestFactory(
            person_id=[contact.id],
            number_of_people=1,  # correct
            primary_contact_first_name="Alice",
            primary_contact_last_name="Smith",
            primary_contact_phone=None,  # stale: differs from the person
            title="Alice Smith",  # already matches the rebuilt title
        )

        result = ar.update_stale_attributes_and_rebuild_title(self.author)

        self.assertTrue(result)

        ar.refresh_from_db()
        # Title is unchanged, but the stale phone field was synced and saved...
        self.assertEqual("Alice Smith", ar.title)
        self.assertEqual(["+44 7700 900 000"], ar.primary_contact_phone)
        # ...and because the title did not change, no interaction was recorded.
        self.assertEqual(0, self._interactions_for(ar).count())

    def test_nothing_needs_updating(self):
        """Nothing changes: no save, no interaction, returns False."""
        ar = MvAccommodationRequestFactory(
            person_id=[self.primary.id],
            number_of_people=1,  # correct
            primary_contact_first_name="Alice",
            primary_contact_last_name="Smith",
            title="Alice Smith",
        )

        result = ar.update_stale_attributes_and_rebuild_title(self.author)

        self.assertFalse(result)

        ar.refresh_from_db()
        self.assertEqual(1, ar.number_of_people)
        self.assertEqual("Alice", ar.primary_contact_first_name)
        self.assertEqual("Smith", ar.primary_contact_last_name)
        self.assertEqual("Alice Smith", ar.title)

        self.assertEqual(0, self._interactions_for(ar).count())

    def test_transaction_rolls_back_on_error(self):
        """If creating the interaction fails, no changes are persisted."""
        ar = MvAccommodationRequestFactory(
            person_id=[self.primary.id, self.other.id],
            number_of_people=9,  # wrong
            primary_contact_first_name="Wrong",
            primary_contact_last_name="Name",
            title="Original title",
        )

        with mock.patch.object(
            MvInteraction,
            "create_interaction",
            side_effect=DatabaseError("boom"),
        ):
            with self.assertRaises(DatabaseError):
                ar.update_stale_attributes_and_rebuild_title(self.author)

        # Re-fetch from the database to confirm the atomic block rolled back.
        persisted = MvAccommodationRequest.objects.get(id=ar.id)
        self.assertEqual(9, persisted.number_of_people)
        self.assertEqual("Wrong", persisted.primary_contact_first_name)
        self.assertEqual("Name", persisted.primary_contact_last_name)
        self.assertEqual("Original title", persisted.title)

        self.assertEqual(0, self._interactions_for(ar).count())
