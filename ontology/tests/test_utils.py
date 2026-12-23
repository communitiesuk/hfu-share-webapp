from datetime import date

from freezegun import freeze_time

from ontology.utils import (
    build_full_name,
    calculate_age,
    derived_properties,
    derived_property,
)
from test_utils.base import BaseSimpleTestCase


class TestBuildFullName(BaseSimpleTestCase):
    def test_returns_full_name_when_both_parts_are_there(self):
        assert build_full_name("Jane", "Doe") == "Jane Doe"

    def test_returns_first_name_when_only_first_name(self):
        assert build_full_name("Jane", None) == "Jane"

    def test_returns_family_name_when_only_family_name(self):
        assert build_full_name(None, "Doe") == "Doe"

    def test_returns_uknown_when_both_none(self):
        assert build_full_name(None, None) == "Unknown"

    def test_returns_uknown_when_both_empty(self):
        assert build_full_name("", "") == "Unknown"

    def test_returns_default_value_when_both_none_and_default_given(self):
        assert build_full_name(None, None, "Not known") == "Not known"

    def test_returns_none_when_both_none_and_default_given_is_none(self):
        assert build_full_name(None, None, None) is None


@freeze_time("2026-06-15")
class TestCalculateAge(BaseSimpleTestCase):
    def test_returns_none_when_no_date_of_birth(self):
        assert calculate_age(None) is None

    def test_counts_birthday_already_passed_this_year(self):
        assert calculate_age(date(2000, 6, 14)) == 26

    def test_counts_birthday_today(self):
        assert calculate_age(date(2000, 6, 15)) == 26

    def test_does_not_count_birthday_later_this_year(self):
        assert calculate_age(date(2000, 6, 16)) == 25

    def test_counts_leap_day_birthday_from_the_day_before(self):
        assert calculate_age(date(2000, 2, 29)) == 26


class TestDerivedProperties(BaseSimpleTestCase):
    class Record:
        @derived_property("Age in years")
        def age(self):
            return 41

        @property
        def nickname(self):
            return "Plain"

    class ChildRecord(Record):
        @derived_property
        def min_age(self):
            return 7

    def test_marked_property_still_computes_its_value(self):
        assert self.Record().age == 41

    def test_finds_marked_properties_with_their_labels(self):
        assert derived_properties(self.Record) == {"age": "Age in years"}

    def test_finds_marked_properties_from_parent_classes(self):
        assert derived_properties(self.ChildRecord) == {
            "age": "Age in years",
            "min_age": "min age",
        }

    def test_ignores_plain_properties(self):
        assert "nickname" not in derived_properties(self.Record)

    def test_defaults_label_from_attribute_name_like_django(self):
        class Record:
            @derived_property
            def date_of_birth(self):
                return None

            @derived_property()
            def max_age(self):
                return 99

        assert derived_properties(Record) == {
            "date_of_birth": "date of birth",
            "max_age": "max age",
        }

    def test_default_label_uses_assigned_name_not_function_name(self):
        def compute(self):
            return 1

        class Record:
            total_count = derived_property(compute)

        assert derived_properties(Record) == {"total_count": "total count"}
