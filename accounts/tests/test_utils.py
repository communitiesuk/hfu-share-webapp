from accounts.enums import GroupType
from accounts.utils import (
    normalize_group_input,
    normalize_groups,
)
from test_utils.base import BaseSimpleTestCase


class TestNormalizeGroups(BaseSimpleTestCase):
    def test_returns_empty_list_when_none(self):
        self.assertEqual(normalize_groups(None), [])

    def test_returns_list_when_single_input(self):
        self.assertEqual(
            normalize_groups(normalize_groups(GroupType.LOCAL_AUTHORITY)),
            [GroupType.LOCAL_AUTHORITY],
        )

    def test_returns_list_when_list_input(self):
        self.assertEqual(
            normalize_groups(normalize_groups([GroupType.LOCAL_AUTHORITY])),
            [GroupType.LOCAL_AUTHORITY],
        )

    def test_returns_set_when_set_input(self):
        self.assertEqual(
            normalize_groups(normalize_groups({GroupType.LOCAL_AUTHORITY})),
            {GroupType.LOCAL_AUTHORITY},
        )

    def test_returns_tuple_when_tuple_input(self):
        self.assertEqual(
            normalize_groups(normalize_groups((GroupType.LOCAL_AUTHORITY,))),
            (GroupType.LOCAL_AUTHORITY,),
        )


class TestNormalizeGroupInput(BaseSimpleTestCase):
    def setUp(self):
        @normalize_group_input
        def example_function(user, group_types, *args, **kwargs):
            return user, group_types, args, kwargs

        self.func = example_function

    def test_single_group_type(self):
        result = self.func("user", GroupType.MHCLG)

        self.assertEqual(result[1], [GroupType.MHCLG])

    def test_list_of_group_types(self):
        result = self.func("user", [GroupType.MHCLG, GroupType.LOCAL_AUTHORITY])

        self.assertEqual(result[1], [GroupType.MHCLG, GroupType.LOCAL_AUTHORITY])

    def test_tuple_of_group_types(self):
        result = self.func("user", (GroupType.MHCLG, GroupType.LOCAL_AUTHORITY))

        self.assertEqual(result[1], (GroupType.MHCLG, GroupType.LOCAL_AUTHORITY))

    def test_none_group_types(self):
        result = self.func("user", None)

        self.assertEqual(result[1], [])

    def test_empty_group_types(self):
        result = self.func("user", [])

        self.assertEqual(result[1], [])

    def test_user_is_preserved(self):
        user = object()

        result = self.func(user, GroupType.MHCLG)

        self.assertIs(result[0], user)

    def test_additional_arguments_are_preserved(self):
        result = self.func("user", GroupType.MHCLG, 123, mode="ALLOW")

        self.assertEqual(result[2], (123,))
        self.assertEqual(result[3], {"mode": "ALLOW"})

    def test_function_metadata_is_preserved(self):
        self.assertEqual(self.func.__name__, "example_function")
