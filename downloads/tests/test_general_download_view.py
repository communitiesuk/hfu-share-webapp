from unittest.mock import call, patch

from bs4 import BeautifulSoup
from django.urls import reverse
from freezegun import freeze_time

from accounts.enums import GroupType
from accounts.tests.base import TestSessionTokenMixin
from downloads.forms import DownloadType
from test_utils.base import BaseTestCase
from user_management.tests.base import (
    UserGroup,
    get_admin_user,
    get_da_user,
    get_la_user,
    get_mhclg_user,
    get_ukvi_user,
    get_user_with_groups,
)


class DownloadsViewGeneralTestCase(TestSessionTokenMixin, BaseTestCase):
    def test_page_title(self):
        user = get_la_user()
        self.client.force_login(user)

        response = self.client.get(reverse("downloads:download-page"))

        self.assertEqual(
            response.context["TITLE"],
            "Download data - Share Homes for Ukraine data - GOV.UK",
        )

    def test_download_view_loads_correctly_for_la_user(self):
        user = get_la_user()
        self.client.force_login(user)

        response = self.client.get(reverse("downloads:download-page"))

        self.assertEqual(response.status_code, 200)
        self.assertContains(response, "All data")
        self.assertContains(response, "Visa applications")
        self.assertContains(response, "Guests")
        self.assertContains(response, "Sponsors and hosts")
        self.assertContains(response, "Accommodation")
        self.assertContains(response, "Applications to sponsor a child")

    def test_download_view_loads_correctly_for_da_user(self):
        user = get_da_user()
        self.client.force_login(user)

        response = self.client.get(reverse("downloads:download-page"))

        self.assertEqual(response.status_code, 200)
        self.assertContains(response, "All data")
        self.assertContains(response, "Visa applications")
        self.assertContains(response, "Guests")
        self.assertContains(response, "Sponsors and hosts")
        self.assertContains(response, "Accommodation")
        self.assertContains(response, "Applications to sponsor a child")

    def test_download_view_loads_correctly_for_admin_user(self):
        user = get_admin_user()
        self.client.force_login(user)

        response = self.client.get(reverse("downloads:download-page"))

        self.assertEqual(response.status_code, 200)
        self.assertContains(response, "All data")
        self.assertContains(response, "Visa applications")
        self.assertContains(response, "Guests")
        self.assertContains(response, "Sponsors and hosts")
        self.assertContains(response, "Accommodation")
        self.assertContains(response, "Applications to sponsor a child")

    def test_only_conditional_radios_have_aria_controls(self):
        user = get_la_user()
        self.client.force_login(user)

        response = self.client.get(reverse("downloads:download-page"))

        html = response.content.decode()
        soup = BeautifulSoup(html, "html.parser")

        aria_controls_element = soup.select_one(
            '[aria-controls="conditional_download_type"]'
        )
        aria_controled_element = soup.select_one("#conditional_download_type")

        self.assertIsNotNone(aria_controls_element)
        self.assertIsNotNone(aria_controled_element)

        for position in range(2, 6):
            postional_aria_controls_element = soup.select_one(
                f'[aria-controls="conditional_download_type_{position}"]'
            )
            self.assertIsNone(postional_aria_controls_element)

    def test_download_view_post_invalid_data(self):
        user = get_admin_user()
        self.client.force_login(user)

        response = self.client.post(
            reverse("downloads:download-page"),
            data={"download_type": ""},
        )

        self.assertContains(response, "govuk-error-summary")
        self.assertContains(response, "govuk-error-message")
        soup = BeautifulSoup(response.content.decode(), "html.parser")
        title = " ".join(soup.title.get_text().split())
        self.assertTrue(title.startswith("Error: Download data"))

    @freeze_time("2024-07-01 12:00:00")
    def test_timestamp_in_bst_summer(self):
        user = get_admin_user()
        self.client.force_login(user)

        response = self.client.post(
            reverse("downloads:download-page"),
            data={"download_type": DownloadType.GUESTS},
        )

        self.assertEqual(response.status_code, 200)
        self.assertIn("24-07-01_13-00", response["Content-Disposition"])

    @freeze_time("2024-01-01 12:00:00")
    def test_timestamp_in_gmt_winter(self):
        user = get_admin_user()
        self.client.force_login(user)

        response = self.client.post(
            reverse("downloads:download-page"),
            data={"download_type": DownloadType.GUESTS},
        )
        self.assertEqual(response.status_code, 200)
        self.assertIn("24-01-01_12-00", response["Content-Disposition"])


@patch("downloads.views.sentry_logger")
class DownloadsViewLoggingTestCase(TestSessionTokenMixin, BaseTestCase):
    def test_sentry_logs_warning_for_dev_group_user_download(self, sentry_logger):
        user = get_admin_user()
        self.client.force_login(user)

        response = self.client.post(
            reverse("downloads:download-page"),
            data={"download_type": DownloadType.ALL},
        )
        self.assertEqual(response.status_code, 200)
        self.assertEqual(
            sentry_logger.warning.call_args_list,
            [
                call(
                    "Download type {download_type} requested by "
                    "{groups} group user ID {user_id}",
                    download_type=DownloadType.ALL,
                    groups=GroupType.DEV,
                    user_id=user.id,
                )
            ],
        )

    def test_sentry_logs_warning_for_mhclg_group_user_download(self, sentry_logger):
        user = get_mhclg_user()
        self.client.force_login(user)

        response = self.client.post(
            reverse("downloads:download-page"),
            data={"download_type": DownloadType.ALL},
        )
        self.assertEqual(response.status_code, 200)
        self.assertEqual(
            sentry_logger.warning.call_args_list,
            [
                call(
                    "Download type {download_type} requested by "
                    "{groups} group user ID {user_id}",
                    download_type=DownloadType.ALL,
                    groups=GroupType.MHCLG,
                    user_id=user.id,
                )
            ],
        )

    def test_sentry_logs_warning_for_homeoffice_group_user_download(
        self, sentry_logger
    ):
        user = get_ukvi_user()
        self.client.force_login(user)

        response = self.client.post(
            reverse("downloads:download-page"),
            data={"download_type": DownloadType.ALL},
        )
        self.assertEqual(response.status_code, 200)
        self.assertEqual(
            sentry_logger.warning.call_args_list,
            [
                call(
                    "Download type {download_type} requested by "
                    "{groups} group user ID {user_id}",
                    download_type=DownloadType.ALL,
                    groups=GroupType.HOME_OFFICE,
                    user_id=user.id,
                )
            ],
        )

    def test_sentry_logs_warning_for_multi_group_user_download(self, sentry_logger):
        user = get_user_with_groups(
            [
                UserGroup(name="mhclg_test", type=GroupType.MHCLG),
                UserGroup(
                    name="mhclg_early_adopters",
                    type=GroupType.MHCLG_EARLY_ADOPTERS,
                ),
            ]
        )
        self.client.force_login(user)

        response = self.client.post(
            reverse("downloads:download-page"),
            data={"download_type": DownloadType.ALL},
        )
        self.assertEqual(response.status_code, 200)
        self.assertEqual(
            sentry_logger.warning.call_args_list,
            [
                call(
                    "Download type {download_type} requested by "
                    "{groups} group user ID {user_id}",
                    download_type=DownloadType.ALL,
                    groups="MHCLG, MHCLG_EARLY_ADOPTERS",
                    user_id=user.id,
                )
            ],
        )

    def test_sentry_skips_warning_for_la_user_download(self, sentry_logger):
        user = get_la_user()
        self.client.force_login(user)

        response = self.client.post(
            reverse("downloads:download-page"),
            data={"download_type": DownloadType.ALL},
        )
        self.assertEqual(response.status_code, 200)
        self.assertEqual(sentry_logger.warning.call_count, 0)

    def test_sentry_skips_warning_for_da_user_download(self, sentry_logger):
        user = get_da_user()
        self.client.force_login(user)

        response = self.client.post(
            reverse("downloads:download-page"),
            data={"download_type": DownloadType.ALL},
        )
        self.assertEqual(response.status_code, 200)
        self.assertEqual(sentry_logger.warning.call_count, 0)
