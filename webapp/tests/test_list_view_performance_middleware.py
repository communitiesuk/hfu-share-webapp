from types import SimpleNamespace
from unittest.mock import call, patch

from django.contrib.auth.models import AnonymousUser
from django.http import HttpResponse
from django.test import RequestFactory
from django_filters.views import FilterView

from accounts.tests.factories import UserFactory
from test_utils.base import BaseTestCase
from user_management.tests.base import get_da_user, get_la_user
from webapp.middleware import ListViewPerformanceMiddleware


class DummyFilterView(FilterView):
    # pylint: disable=view-missing-access-control
    filterset_class = SimpleNamespace(
        base_filters={"visa_status": object(), "category": object()}
    )


class NotAFilterView:
    pass


class ListViewPerformanceMiddlewareTests(BaseTestCase):
    def setUp(self):
        self.rf = RequestFactory()
        sentry_enabled_patcher = patch(
            "webapp.middleware.settings.SENTRY_ENABLED",
            True,
        )
        sentry_enabled_patcher.start()
        self.addCleanup(sentry_enabled_patcher.stop)

    def _request(self, data=None, user=None, view_class=DummyFilterView):
        request = self.rf.get("/guests/", data or {})
        request.user = user or AnonymousUser()
        func = SimpleNamespace(view_class=view_class) if view_class else None
        request.resolver_match = SimpleNamespace(func=func, view_name="guests:list")
        return request

    def _run(self, request, response=None, get_response=None):
        response = response if response is not None else HttpResponse("ok")
        get_response = get_response or (lambda _request: response)
        middleware = ListViewPerformanceMiddleware(get_response)
        view_func = getattr(
            getattr(request, "resolver_match", None),
            "func",
            None,
        )
        middleware.process_view(request, view_func, (), {})
        return middleware(request)

    def _patch_emit(self, perf_counter=(0.0, 0.25)):
        """Start the Sentry/timer patches and return the mocks."""
        patchers = {
            "perf": patch(
                "webapp.middleware.time_perf_counter",
                side_effect=list(perf_counter),
            ),
            "dist": patch("webapp.middleware.sentry_sdk.metrics.distribution"),
            "count": patch("webapp.middleware.sentry_sdk.metrics.count"),
            "log": patch("webapp.middleware.log_event"),
        }
        mocks = {name: patcher.start() for name, patcher in patchers.items()}
        for patcher in patchers.values():
            self.addCleanup(patcher.stop)
        return mocks

    @staticmethod
    def _list_request_attributes(mocks: dict) -> dict:
        for metric_call in mocks["count"].call_args_list:
            if metric_call.args[0] == "list_request":
                return metric_call.kwargs["attributes"]
        raise AssertionError("list_request metric was not emitted")

    def test_plain_list_emits_metrics_without_structured_log(self):
        mocks = self._patch_emit()
        response = HttpResponse("ok")

        returned = self._run(self._request(), response=response)

        self.assertIs(returned, response)

        expected_attributes = {
            "page": "guests:list",
            "operation": "none",
            "visibility_scope": "other_restricted",
            "status": "2xx",
            "exact_match": "false",
            "search_tokens_bucket": "0",
            "page_number_bucket": "1",
        }

        mocks["count"].assert_called_once_with(
            "list_request", 1, attributes=expected_attributes
        )
        self.assertEqual(mocks["dist"].call_count, 5)
        self.assertEqual(
            mocks["dist"].call_args_list,
            [
                call(
                    "list_request_duration",
                    250.0,
                    unit="millisecond",
                    attributes=expected_attributes,
                ),
                call(
                    "list_request_db_time",
                    0.0,
                    unit="millisecond",
                    attributes=expected_attributes,
                ),
                call(
                    "list_request_slowest_query",
                    0.0,
                    unit="millisecond",
                    attributes=expected_attributes,
                ),
                call(
                    "list_request_query_count",
                    0,
                    unit="none",
                    attributes=expected_attributes,
                ),
                call(
                    "list_request_filter_count",
                    0,
                    unit="none",
                    attributes=expected_attributes,
                ),
            ],
        )
        mocks["count"].assert_called_once_with(
            "list_request", 1, attributes=expected_attributes
        )
        mocks["log"].assert_not_called()

    def test_operation_search(self):
        mocks = self._patch_emit()
        self._run(self._request(data={"search": "Smith"}))

        attributes = self._list_request_attributes(mocks)
        self.assertEqual(attributes["operation"], "search")
        self.assertEqual(attributes["exact_match"], "false")
        self.assertEqual(attributes["search_tokens_bucket"], "1")

    def test_operation_filter(self):
        mocks = self._patch_emit()
        self._run(self._request(data={"visa_status": "APPROVED"}))

        attributes = self._list_request_attributes(mocks)
        self.assertEqual(attributes["operation"], "filter")
        mocks["count"].assert_any_call(
            "list_filter_used",
            1,
            attributes={"page": "guests:list", "filter": "visa_status"},
        )

    def test_operation_both(self):
        mocks = self._patch_emit()
        self._run(self._request(data={"search": "Smith", "visa_status": "APPROVED"}))

        attributes = self._list_request_attributes(mocks)
        self.assertEqual(attributes["operation"], "both")

    def test_multi_value_filter_with_trailing_empty_is_detected(self):
        # getlist, not .items(): the real value must still register as a filter
        # even though the last value for the key is empty.
        mocks = self._patch_emit()
        self._run(self._request(data={"visa_status": ["APPROVED", ""]}))

        attributes = self._list_request_attributes(mocks)
        self.assertEqual(attributes["operation"], "filter")

    def test_filter_param_with_only_empty_values_is_not_a_filter(self):
        mocks = self._patch_emit()
        self._run(self._request(data={"visa_status": ["", ""]}))

        attributes = self._list_request_attributes(mocks)
        self.assertEqual(attributes["operation"], "none")

    def test_only_declared_filters_are_counted(self):
        mocks = self._patch_emit()
        self._run(
            self._request(
                data={
                    "visa_status": "APPROVED",
                    "unknown": "ignored",
                }
            )
        )

        self.assertEqual(
            self._list_request_attributes(mocks)["operation"],
            "filter",
        )
        mocks["count"].assert_any_call(
            "list_filter_used",
            1,
            attributes={"page": "guests:list", "filter": "visa_status"},
        )
        self.assertEqual(
            sum(
                metric_call.args[0] == "list_filter_used"
                for metric_call in mocks["count"].call_args_list
            ),
            1,
        )

    def test_filter_subwidget_counts_as_its_declared_filter(self):
        mocks = self._patch_emit()
        self._run(self._request(data={"category_0": "A"}))

        mocks["count"].assert_any_call(
            "list_filter_used",
            1,
            attributes={"page": "guests:list", "filter": "category"},
        )

    def test_status_classification(self):
        for status_code, expected in (
            (200, "2xx"),
            (302, "3xx"),
            (404, "4xx"),
            (500, "5xx"),
        ):
            with self.subTest(status_code=status_code):
                mocks = self._patch_emit()
                self._run(self._request(), response=HttpResponse(status=status_code))

                attributes = self._list_request_attributes(mocks)
                self.assertEqual(attributes["status"], expected)

    def test_exact_match_quoted_search(self):
        mocks = self._patch_emit()
        self._run(self._request(data={"search": '"Smith Jones"'}))

        attributes = self._list_request_attributes(mocks)
        self.assertEqual(attributes["exact_match"], "true")
        self.assertEqual(attributes["search_tokens_bucket"], "2")

    def test_slow_request_logs_warning(self):
        mocks = self._patch_emit(perf_counter=(0.0, 3.5))
        self._run(self._request(data={"visa_status": "APPROVED"}))

        self.assertEqual(mocks["log"].call_args.kwargs["level"], "warning")
        self.assertEqual(
            mocks["log"].call_args.kwargs["visibility_scope"],
            "other_restricted",
        )
        self.assertEqual(mocks["log"].call_args.kwargs["filter_count"], 1)
        self.assertEqual(mocks["log"].call_args.kwargs["filters"], "visa_status")

    def test_slow_request_threshold_is_configurable(self):
        mocks = self._patch_emit(perf_counter=(0.0, 0.75))
        with patch(
            "webapp.middleware.settings.SLOW_REQUEST_THRESHOLD_SECONDS",
            0.5,
        ):
            self._run(self._request())

        self.assertEqual(mocks["log"].call_args.kwargs["level"], "warning")

    def test_server_error_logs_even_when_fast(self):
        mocks = self._patch_emit()
        self._run(self._request(), response=HttpResponse(status=500))

        self.assertEqual(mocks["log"].call_args.kwargs["status"], "5xx")

    def test_non_filter_view_emits_nothing(self):
        mocks = self._patch_emit()
        self._run(self._request(view_class=NotAFilterView))

        mocks["count"].assert_not_called()
        mocks["dist"].assert_not_called()
        mocks["log"].assert_not_called()

    def test_missing_resolver_match_emits_nothing(self):
        mocks = self._patch_emit()
        request = self._request(view_class=None)
        request.resolver_match = None
        self._run(request)

        mocks["count"].assert_not_called()
        mocks["log"].assert_not_called()

    def test_process_view_failure_does_not_break_request(self):
        response = HttpResponse("ok")
        request = self._request()
        middleware = ListViewPerformanceMiddleware(lambda _request: response)

        with (
            patch.object(
                middleware,
                "_is_filter_view",
                side_effect=RuntimeError("boom"),
            ),
            patch("webapp.middleware.logger") as mock_logger,
        ):
            middleware.process_view(request, request.resolver_match.func, (), {})
            returned = middleware(request)

        self.assertIs(returned, response)
        mock_logger.exception.assert_called_once_with(
            "Failed to process view for list view performance metrics"
        )

    def test_raw_search_term_is_never_emitted(self):
        secret = "SensitiveName"
        mocks = self._patch_emit()
        self._run(self._request(data={"search": secret}))

        all_calls = (
            mocks["count"].call_args_list
            + mocks["dist"].call_args_list
            + mocks["log"].call_args_list
        )
        self.assertNotIn(secret, repr(all_calls))

    def test_emission_failure_never_raises(self):
        response = HttpResponse("ok")
        with (
            patch("webapp.middleware.time_perf_counter", side_effect=[0.0, 0.25]),
            patch(
                "webapp.middleware.sentry_sdk.metrics.count",
                side_effect=RuntimeError("boom"),
            ),
            patch("webapp.middleware.sentry_sdk.metrics.distribution"),
            patch("webapp.middleware.log_event"),
            patch("webapp.middleware.logger") as mock_logger,
        ):
            returned = self._run(self._request(), response=response)

        self.assertIs(returned, response)
        mock_logger.exception.assert_called_once()

    def test_sentry_disabled_skips_emission(self):
        response = HttpResponse("ok")
        with (
            patch("webapp.middleware.settings.SENTRY_ENABLED", False),
            patch("webapp.middleware.sentry_sdk.metrics.count") as mock_count,
            patch("webapp.middleware.log_event") as mock_log,
        ):
            returned = self._run(self._request(), response=response)

        self.assertIs(returned, response)
        mock_count.assert_not_called()
        mock_log.assert_not_called()

    def test_la_user_has_la_restricted_scope(self):
        mocks = self._patch_emit()
        self._run(self._request(user=get_la_user()))

        attributes = self._list_request_attributes(mocks)
        self.assertEqual(attributes["visibility_scope"], "la_restricted")

    def test_devolved_administration_user_has_da_restricted_scope(self):
        mocks = self._patch_emit()
        self._run(self._request(user=get_da_user()))

        attributes = self._list_request_attributes(mocks)
        self.assertEqual(attributes["visibility_scope"], "da_restricted")

    def test_user_with_la_and_da_groups_has_da_restricted_scope(self):
        user = get_la_user()
        da_user = get_da_user()
        user.groups.add(*da_user.groups.all())

        mocks = self._patch_emit()
        self._run(self._request(user=user))

        attributes = self._list_request_attributes(mocks)
        self.assertEqual(attributes["visibility_scope"], "da_restricted")

    def test_privileged_group_takes_precedence_over_restricted_group(self):
        user = get_da_user()
        dev_user = UserFactory(is_dev=True)
        user.groups.add(*dev_user.groups.all())

        mocks = self._patch_emit()
        self._run(self._request(user=user))

        attributes = self._list_request_attributes(mocks)
        self.assertEqual(attributes["visibility_scope"], "unrestricted")
