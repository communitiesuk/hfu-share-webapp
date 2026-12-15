import logging
import uuid
from dataclasses import dataclass
from time import perf_counter as time_perf_counter
from time import perf_counter_ns as time_perf_counter_ns

from django.db import connection
from django.http import Http404, HttpRequest, HttpResponse
from django.shortcuts import redirect
from django_filters.views import FilterView

from accounts.enums import GroupType
from case_management import settings
from webapp.enhanced_sentry_logging import (
    log_event,
    record_count_metric,
    record_distribution_metric,
)
from webapp.metrics import (
    get_page_number_bucket,
    get_token_count_bucket,
)
from webapp.search import query_to_tokens

logger = logging.getLogger(__name__)


@dataclass
class ListViewStats:
    query_count: int = 0
    db_seconds: float = 0.0
    slowest_query_seconds: float = 0.0


class HealthCheckMiddleware:
    def __init__(self, get_response):
        self.get_response = get_response

    def __call__(self, request):
        if request.path == "/health":
            return HttpResponse("ok")
        return self.get_response(request)


class RequestTimeMiddleware:
    def __init__(self, get_response):
        self.get_response = get_response

    def __call__(self, request):
        start_time = time_perf_counter_ns()
        request_id = str(uuid.uuid4())[:6]

        # Log user if available in session
        user = request.user
        user_id = f"User ID {user.id}" if user.is_authenticated else "Unknown user ID"

        logger.info(
            "%s started request %s to %s.",
            user_id,
            request_id,
            request.get_full_path(),
        )
        response = self.get_response(request)

        processing_time = time_perf_counter_ns() - start_time

        logger.info(
            "Request %s to %s took %.6f seconds.",
            request_id,
            request.get_full_path(),
            processing_time / 1e9,
        )

        if settings.SENTRY_ENABLED:
            try:
                self._emit(request, response, processing_time)
            except Exception:  # noqa: BLE001 - metrics must never break a request
                logger.exception("Failed to emit request time performance metrics")

        return response

    def process_template_response(self, _, response):
        response.context_data["environment"] = settings.ENVIRONMENT

        return response

    def _emit(
        self,
        request: HttpRequest,
        response: HttpResponse,
        processing_time: float,
    ) -> None:
        resolver_match = getattr(request, "resolver_match", None)
        attributes = {
            "method": request.method,
            "route": getattr(resolver_match, "route", "unknown"),
            "status": response.status_code,
        }

        record_distribution_metric(
            "request_duration",
            processing_time / 1e6,
            "millisecond",
            attributes=attributes,
        )


class AdminAreaRestrictionMiddleware:
    def __init__(self, get_response):
        self.get_response = get_response

    def __call__(self, request):
        if request.path.startswith("/admin"):
            user = request.user
            if not user.is_authenticated or not user.is_staff:
                raise Http404("Not found")
        return self.get_response(request)


class LandingPageRedirectMiddleware:
    def __init__(self, get_response):
        self.get_response = get_response

    def __call__(self, request):
        if request.method == "GET" and request.path == "/":
            redirect_response = self.landing_page_redirect(request)
            if redirect_response:
                return redirect_response

        return self.get_response(request)

    def landing_page_redirect(self, request):
        if request.user.is_authenticated:
            return redirect("webapp:landing-page")
        # User isn't logged in.
        # No action here: LoginRequiredMiddleware will handle this instead.
        return None


class PermissionsPolicyMiddleware:
    def __init__(self, get_response):
        self.get_response = get_response

    def __call__(self, request):
        response = self.get_response(request)

        # Deny everything by default — empty () for each feature
        response.headers["Permissions-Policy"] = (
            "microphone=(), camera=(), geolocation=(), "  # Privacy
            "autoplay=(), fullscreen=(), picture-in-picture=(), "  # Video features
            "payment=(), usb=(), "  # Payment and USB access
            "accelerometer=(), gyroscope=(), magnetometer=(), "  # Sensors
            "publickey-credentials-get=(), display-capture=(), web-share=(), "  # Misc
            "interest-cohort=()"  # FLoC
        )

        return response


class GoogleAnalyticsMiddleware:
    def __init__(self, get_response):
        self.get_response = get_response

    def __call__(self, request):
        return self.get_response(request)

    def process_template_response(self, request, response):
        cookie_consent = request.COOKIES.get("cookie_consent", "unknown")
        response.context_data["cookie_consent"] = cookie_consent

        if (
            settings.GOOGLE_ANALYTICS_ID
            and settings.GOOGLE_ANALYTICS_ENABLED == "Enabled"
        ):
            # Include cookie banner code
            response.context_data["analytics_enabled"] = True
            response.context_data["google_analytics_id"] = settings.GOOGLE_ANALYTICS_ID

        if cookie_consent == "true":
            # Enable analytics events
            response.context_data["analytics_consent_granted"] = True
        elif cookie_consent in ["false", "unknown"]:
            # Make absolutely sure the consent is disabled
            response.context_data["analytics_consent_granted"] = False
        else:
            # Don't log the unknown value directly in case of malicious cookie/PII
            logger.warning("Analytics consent cookie value not recognised")

        return response


class ListViewPerformanceMiddleware:
    def __init__(self, get_response):
        self.get_response = get_response

    def __call__(self, request: HttpRequest) -> HttpResponse:
        if not settings.SENTRY_ENABLED:
            return self.get_response(request)

        stats = ListViewStats()

        def collector(execute, sql, params, many, context):
            start = time_perf_counter()
            try:
                return execute(sql, params, many, context)
            finally:
                elapsed = time_perf_counter() - start
                stats.query_count += 1
                stats.db_seconds += elapsed
                stats.slowest_query_seconds = max(
                    stats.slowest_query_seconds,
                    elapsed,
                )

        wall_start = time_perf_counter()
        with connection.execute_wrapper(collector):
            response = self.get_response(request)
        wall_seconds = time_perf_counter() - wall_start

        try:
            if getattr(request, "_is_filter_view", False):
                self._emit(request, response, wall_seconds, stats)
        except Exception:  # noqa: BLE001 - metrics must never break a request
            logger.exception("Failed to emit list view performance metrics")

        return response

    def process_view(self, request, view_func, view_args, view_kwargs):
        try:
            request._is_filter_view = self._is_filter_view(view_func)
            request._filter_names = self._filter_names(request, view_func)
        except Exception:  # noqa: BLE001 - metrics must never break a request
            logger.exception("Failed to process view for list view performance metrics")

        return None

    @staticmethod
    def _is_filter_view(view_func) -> bool:
        if not settings.SENTRY_ENABLED:
            return False

        view_class = getattr(view_func, "view_class", None)

        return isinstance(view_class, type) and issubclass(view_class, FilterView)

    @staticmethod
    def _filter_names(request: HttpRequest, view_func) -> list[str]:
        if not settings.SENTRY_ENABLED:
            return []

        view_class = getattr(view_func, "view_class", None)
        filterset_class = getattr(view_class, "filterset_class", None)
        filter_names = getattr(filterset_class, "base_filters", {})

        applied_filters = set()
        for param in request.GET:
            if not any(value.strip() for value in request.GET.getlist(param)):
                continue
            if param in filter_names:
                applied_filters.add(param)
            elif param[-1:].isdigit():
                base_name = "_".join(param.split("_")[:-1])
                if base_name in filter_names:
                    applied_filters.add(base_name)

        return sorted(applied_filters)

    @staticmethod
    def _operation(has_search: bool, has_filters: bool) -> str:
        if has_search:
            return "both" if has_filters else "search"
        return "filter" if has_filters else "none"

    def _emit(
        self,
        request: HttpRequest,
        response: HttpResponse,
        wall_seconds: float,
        stats: ListViewStats,
    ) -> None:
        duration_ms = wall_seconds * 1000
        db_ms = stats.db_seconds * 1000
        slowest_ms = stats.slowest_query_seconds * 1000
        query_count = stats.query_count

        search_raw = (request.GET.get("search") or "").strip()
        is_exact_match = (
            len(search_raw) >= 2
            and search_raw.startswith('"')
            and search_raw.endswith('"')
        )
        search_text = search_raw[1:-1] if is_exact_match else search_raw
        token_count = len(query_to_tokens(search_text))
        has_search = bool(search_raw)
        filter_names = getattr(request, "_filter_names", [])
        has_filters = bool(filter_names)
        operation = self._operation(has_search, has_filters)

        try:
            page_number = int(request.GET.get("page", 1))
        except (TypeError, ValueError):
            page_number = 1

        visibility_scope = self._visibility_scope(request)
        status = f"{response.status_code // 100}xx"

        page = getattr(getattr(request, "resolver_match", None), "view_name", "unknown")

        attributes = {
            "page": page,
            "operation": operation,
            "visibility_scope": visibility_scope,
            "status": status,
            "exact_match": "true" if is_exact_match else "false",
            "search_tokens_bucket": get_token_count_bucket(token_count),
            "page_number_bucket": get_page_number_bucket(page_number),
        }

        record_count_metric("list_request", 1, attributes=attributes)
        record_distribution_metric(
            "list_request_duration",
            duration_ms,
            unit="millisecond",
            attributes=attributes,
        )
        record_distribution_metric(
            "list_request_db_time",
            db_ms,
            unit="millisecond",
            attributes=attributes,
        )
        record_distribution_metric(
            "list_request_slowest_query",
            slowest_ms,
            unit="millisecond",
            attributes=attributes,
        )
        record_distribution_metric(
            "list_request_query_count",
            query_count,
            unit="none",
            attributes=attributes,
        )
        record_distribution_metric(
            "list_request_filter_count",
            len(filter_names),
            unit="none",
            attributes=attributes,
        )
        for filter_name in filter_names:
            record_count_metric(
                "list_filter_used",
                1,
                attributes={"page": page, "filter": filter_name},
            )

        if (
            wall_seconds >= settings.SLOW_REQUEST_THRESHOLD_SECONDS
            or response.status_code >= 500
        ):
            log_event(
                "list_request",
                level="warning",
                page=page,
                operation=operation,
                visibility_scope=visibility_scope,
                status=status,
                duration_ms=round(duration_ms, 1),
                db_ms=round(db_ms, 1),
                slowest_query_ms=round(slowest_ms, 1),
                query_count=query_count,
                page_number=page_number,
                search_len=len(search_raw),
                search_tokens=token_count,
                exact_match=is_exact_match,
                filter_count=len(filter_names),
                filters=",".join(filter_names),
            )

    @staticmethod
    def _visibility_scope(request: HttpRequest) -> str:
        user = getattr(request, "user", None)
        if user is None or not getattr(user, "is_authenticated", False):
            return "other_restricted"
        if hasattr(user, "get_group_types"):
            group_types = set(user.get_group_types())
        elif hasattr(user, "groups"):
            group_types = set(
                user.groups.values_list(
                    "groupinfo__group_type",
                    flat=True,
                )
            )
        else:
            return "other_restricted"

        if group_types & {
            GroupType.DEV,
            GroupType.HOME_OFFICE,
            GroupType.MHCLG,
            GroupType.SERVICE_SUPPORT,
        }:
            return "unrestricted"

        if group_types & {
            GroupType.DEVOLVED_ADMINISTRATION,
            GroupType.DEVOLVED_ADMINISTRATION_EARLY_ADOPTERS,
        }:
            return "da_restricted"

        if group_types & {
            GroupType.LOCAL_AUTHORITY,
            GroupType.LOCAL_AUTHORITY_EARLY_ADOPTERS,
            GroupType.LOCAL_AUTHORITY_BROWSER_TEST,
        }:
            return "la_restricted"

        return "other_restricted"
