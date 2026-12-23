from ontology.tests.factories import (
    MvAccommodationRequestFactory,
    MvPersonFactory,
    date_of_birth_for_age,
)
from test_utils.base import BaseTestCase


class MvAccommodationRequestContainsMinors(BaseTestCase):
    def build_request(self, *guests):
        return MvAccommodationRequestFactory(
            person_id=[guest.id for guest in guests],
            number_of_people=len(guests),
        )

    def test_contains_minors_when_a_guest_is_under_eighteen(self):
        adult = MvPersonFactory(date_of_birth=date_of_birth_for_age(40))
        child = MvPersonFactory(date_of_birth=date_of_birth_for_age(8))

        self.assertTrue(self.build_request(adult, child).contains_minors())

    def test_does_not_contain_minors_when_every_guest_is_eighteen_or_over(self):
        adult = MvPersonFactory(date_of_birth=date_of_birth_for_age(40))
        eighteen = MvPersonFactory(date_of_birth=date_of_birth_for_age(18))

        self.assertFalse(self.build_request(adult, eighteen).contains_minors())

    def test_guest_without_a_date_of_birth_counts_as_an_adult(self):
        unknown = MvPersonFactory(date_of_birth=None)

        self.assertFalse(self.build_request(unknown).contains_minors())

    def test_empty_request_does_not_contain_minors(self):
        self.assertFalse(self.build_request().contains_minors())

    def test_age_range_comes_from_the_guests(self):
        request = self.build_request(
            MvPersonFactory(date_of_birth=date_of_birth_for_age(8)),
            MvPersonFactory(date_of_birth=date_of_birth_for_age(40)),
            MvPersonFactory(date_of_birth=None),
        )

        self.assertEqual(8, request.min_age)
        self.assertEqual(40, request.max_age)

    def test_age_range_is_none_when_no_guest_has_a_date_of_birth(self):
        request = self.build_request(MvPersonFactory(date_of_birth=None))

        self.assertIsNone(request.min_age)
        self.assertIsNone(request.max_age)
