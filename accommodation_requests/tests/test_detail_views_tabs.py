from unittest.mock import patch

from django.urls import reverse

from accounts.tests.base import TestSessionTokenMixin
from ontology.models import MvAccommodationRequest
from ontology.tests.factories import (
    MvAccommodationRequestFactory,
)
from test_utils.base import BaseTestCase
from user_management.tests.base import (
    get_admin_user,
    get_da_user,
    get_la_user,
    get_mhclg_user,
    get_service_support_user,
    get_ukvi_user,
)


class AccommodationRequestDetailViewsTabsTestCase(TestSessionTokenMixin, BaseTestCase):
    def setUp(self):
        super().setUp()
        self.accommodation_request = MvAccommodationRequestFactory(
            title="Test Accommodation Request",
            checks_status=MvAccommodationRequest.ChecksStatus.CHECKS_REQUIRED,
        )

        self.ltla_accommodation_request = MvAccommodationRequestFactory(
            title="LTLA Accommodation Request",
            checks_status=MvAccommodationRequest.ChecksStatus.CHECKS_REQUIRED,
            ltla_name=["ltla_test"],
        )

        self.da_accommodation_request = MvAccommodationRequestFactory(
            title="LTLA Accommodation Request",
            checks_status=MvAccommodationRequest.ChecksStatus.CHECKS_REQUIRED,
            ltla_name=["Aberdeenshire"],
            utla_name=["Aberdeenshire"],
        )

        self.accommodation_request_detail_views_tab_urls = [
            "accommodation-requests:detail-overview",
            "accommodation-requests:detail-safeguarding-checks",
            "accommodation-requests:detail-actions",
            "accommodation-requests:detail-linked-records",
            "accommodation-requests:detail-properties",
            "accommodation-requests:detail-comments",
            "accommodation-requests:detail-history",
        ]

    def test_detail_view_does_not_emit_list_performance_metrics(self):
        user = get_admin_user()
        self.client.force_login(user)

        with (
            patch("webapp.middleware.settings.SENTRY_ENABLED", True),
            patch("webapp.middleware.time_perf_counter", return_value=0),
            patch("webapp.middleware.record_count_metric") as mock_count,
            patch("webapp.middleware.record_distribution_metric") as mock_distribution,
        ):
            response = self.client.get(
                reverse(
                    "accommodation-requests:detail-overview",
                    args=[self.accommodation_request.pk],
                )
            )

        self.assertEqual(response.status_code, 200)

        performance_count_metrics = [
            "list_request",
            "list_filter_used",
        ]
        performance_distribution_metrics = [
            "list_request_duration",
            "list_request_db_time",
            "list_request_slowest_query",
            "list_request_query_count",
            "list_request_filter_count",
        ]

        self.assertEqual(
            sum(
                metric_call.args[0] in performance_count_metrics
                for metric_call in mock_count.call_args_list
            ),
            0,
        )
        self.assertEqual(
            sum(
                metric_call.args[0] in performance_distribution_metrics
                for metric_call in mock_distribution.call_args_list
            ),
            0,
        )

    def test_on_each_view_all_tabs_render_for_admin_user(
        self,
    ):
        user = get_admin_user()
        self.client.force_login(user)

        for tab_url in self.accommodation_request_detail_views_tab_urls:
            response = self.client.get(
                reverse(
                    tab_url,
                    args=[self.accommodation_request.pk],
                )
            )

            self.assertContains(response, "Overview")
            self.assertContains(response, "Safeguarding checks")
            self.assertContains(response, "Actions")
            self.assertContains(response, "Linked records")
            self.assertContains(response, "Properties")
            self.assertContains(response, "Comments")
            self.assertContains(response, "History")

    def test_on_each_view_all_tabs_render_for_mhclg_user(
        self,
    ):
        user = get_mhclg_user()
        self.client.force_login(user)

        for tab_url in self.accommodation_request_detail_views_tab_urls:
            response = self.client.get(
                reverse(
                    tab_url,
                    args=[self.accommodation_request.pk],
                )
            )

            self.assertContains(response, "Overview")
            self.assertContains(response, "Safeguarding checks")
            self.assertContains(response, "Actions")
            self.assertContains(response, "Linked records")
            self.assertContains(response, "Properties")
            self.assertContains(response, "Comments")
            self.assertContains(response, "History")

    def test_on_each_view_history_tab_does_render_for_la_user(
        self,
    ):
        user = get_la_user()
        self.client.force_login(user)

        for tab_url in self.accommodation_request_detail_views_tab_urls:
            if tab_url == "accommodation-requests:detail-history":
                continue

            response = self.client.get(
                reverse(
                    tab_url,
                    args=[self.ltla_accommodation_request.pk],
                )
            )

            self.assertContains(response, "Overview")
            self.assertContains(response, "Safeguarding checks")
            self.assertContains(response, "Actions")
            self.assertContains(response, "Linked records")
            self.assertContains(response, "Properties")
            self.assertContains(response, "Comments")
            self.assertContains(response, "History")

    def test_on_each_view_history_tab_does_render_for_da_user(
        self,
    ):
        user = get_da_user()
        self.client.force_login(user)

        for tab_url in self.accommodation_request_detail_views_tab_urls:
            if tab_url == "accommodation-requests:detail-history":
                continue

            response = self.client.get(
                reverse(
                    tab_url,
                    args=[self.da_accommodation_request.pk],
                )
            )

            self.assertContains(response, "Overview")
            self.assertContains(response, "Safeguarding checks")
            self.assertContains(response, "Actions")
            self.assertContains(response, "Linked records")
            self.assertContains(response, "Properties")
            self.assertContains(response, "Comments")
            self.assertContains(response, "History")

    def test_on_each_view_history_tab_does_render_for_ukvi_user(
        self,
    ):
        user = get_ukvi_user()
        self.client.force_login(user)

        for tab_url in self.accommodation_request_detail_views_tab_urls:
            if (
                tab_url == "accommodation-requests:detail-history"
                or tab_url == "accommodation-requests:detail-actions"
            ):
                continue

            response = self.client.get(
                reverse(
                    tab_url,
                    args=[self.accommodation_request.pk],
                )
            )

            self.assertContains(response, "Overview")
            self.assertContains(response, "Safeguarding checks")
            self.assertNotContains(response, "Actions")
            self.assertContains(response, "Linked records")
            self.assertContains(response, "Properties")
            self.assertContains(response, "Comments")
            self.assertContains(response, "History")

    def test_on_each_view_history_tab_does_render_for_service_support_user(
        self,
    ):
        user = get_service_support_user()
        self.client.force_login(user)

        for tab_url in self.accommodation_request_detail_views_tab_urls:
            if tab_url == "accommodation-requests:detail-history":
                continue

            response = self.client.get(
                reverse(
                    tab_url,
                    args=[self.accommodation_request.pk],
                )
            )

            self.assertContains(response, "Overview")
            self.assertContains(response, "Safeguarding checks")
            self.assertContains(response, "Actions")
            self.assertContains(response, "Linked records")
            self.assertContains(response, "Properties")
            self.assertContains(response, "Comments")
            self.assertContains(response, "History")
