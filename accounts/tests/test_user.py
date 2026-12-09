from unittest.mock import call, patch

from accounts.models import User
from accounts.models.User import get_superuser_emails_excluding_new_user
from case_management.settings import ADMIN_USER_CREATED_EMAIL_TEMPLATE
from test_utils.base import BaseTestCase


class GetSuperuserEmailListTestCase(BaseTestCase):
    @patch("accounts.models.User.send_email")
    def test_get_superuser_emails_excludes_given_username(self, send_email):
        # Patch the existing superuser check temporarily during the
        # creation of the initial superuser
        with patch(
            "accounts.models.User.get_superuser_emails_excluding_new_user"
        ) as su_emails:
            su_emails.return_value = []
            existing_user = User(
                username="existing_superuser_user",
                email="superuser@example.com",
            )
            existing_user.is_superuser = True
            existing_user.save()

        new_user = User(username="new_superuser_user")
        new_user.is_superuser = True
        new_user.save()

        email_list = get_superuser_emails_excluding_new_user("new_superuser_user")

        self.assertEqual(email_list, ["superuser@example.com"])

    def test_superuser_check_throws_error_if_noone_to_email(self):
        with self.assertRaises(Exception) as exc:
            existing_user = User(
                username="new_superuser_user",
                email="superuser@example.com",
            )
            existing_user.is_superuser = True
            existing_user.save()

        self.assertEqual(
            exc.exception.args[0],
            "No existing superuser accounts found when "
            "alerting on new staff/superuser permissions. "
            "Please investigate immediately.",
        )


class CheckStaffPermissionsChangeTestCase(BaseTestCase):
    @patch("accounts.models.User.get_superuser_emails_excluding_new_user")
    @patch("accounts.models.User.send_email")
    def test_create_staff_user_sends_email(self, send_email, email_list):
        email_list.return_value = ["su@example.com"]

        user = User(username="new_staff_user", is_staff=True)
        user.save()

        self.assertEqual(send_email.call_count, 1)
        assert send_email.call_args_list == [
            call(
                "su@example.com",
                ADMIN_USER_CREATED_EMAIL_TEMPLATE,
                {"username": "new_staff_user"},
            )
        ]

    @patch("accounts.models.User.get_superuser_emails_excluding_new_user")
    @patch("accounts.models.User.send_email")
    def test_create_superuser_user_sends_email(self, send_email, email_list):
        email_list.return_value = ["su@example.com"]

        user = User(username="new_superuser_user", is_superuser=True)
        user.save()

        self.assertEqual(send_email.call_count, 1)
        assert send_email.call_args_list == [
            call(
                "su@example.com",
                ADMIN_USER_CREATED_EMAIL_TEMPLATE,
                {"username": "new_superuser_user"},
            )
        ]

    @patch("accounts.models.User.get_superuser_emails_excluding_new_user")
    @patch("accounts.models.User.send_email")
    def test_create_standard_user_does_not_send_email(self, send_email, email_list):
        email_list.return_value = ["su@example.com"]
        user = User(username="new_standard_user")
        user.save()

        self.assertEqual(send_email.call_count, 0)

    @patch("accounts.models.User.get_superuser_emails_excluding_new_user")
    @patch("accounts.models.User.send_email")
    def test_edit_user_sends_email_if_staff(self, send_email, email_list):
        email_list.return_value = ["su@example.com"]
        user = User(username="standard_user_to_be_staff")
        user.save()

        self.assertEqual(send_email.call_count, 0)

        user.refresh_from_db()
        user.is_staff = True
        user.save()

        self.assertEqual(send_email.call_count, 1)
        assert send_email.call_args_list == [
            call(
                "su@example.com",
                ADMIN_USER_CREATED_EMAIL_TEMPLATE,
                {"username": "standard_user_to_be_staff"},
            )
        ]

    @patch("accounts.models.User.get_superuser_emails_excluding_new_user")
    @patch("accounts.models.User.send_email")
    def test_edit_user_sends_email_if_superuser(self, send_email, email_list):
        email_list.return_value = ["su@example.com"]
        user = User(username="standard_user_to_be_superuser")
        user.save()

        self.assertEqual(send_email.call_count, 0)

        user.is_superuser = True
        user.save()

        self.assertEqual(send_email.call_count, 1)
        assert send_email.call_args_list == [
            call(
                "su@example.com",
                ADMIN_USER_CREATED_EMAIL_TEMPLATE,
                {"username": "standard_user_to_be_superuser"},
            )
        ]
