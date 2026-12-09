from functools import wraps
from typing import Any

from django.db import models
from sentry_sdk import logger as sentry_logger

from case_management.settings import sentry_sdk


def _as_sentry_log_value(value: Any) -> Any:
    if isinstance(value, (bool, int, float)):
        return value
    if value is None:
        return "None"
    return str(value)


def _is_empty(value: Any) -> bool:
    if value is None:
        return True
    if isinstance(value, (bool, int, float)):
        return False
    return not value


def _values_match_or_both_empty(in_memory: Any, in_db: Any) -> bool:
    if in_memory == in_db:
        return True
    return _is_empty(in_memory) and _is_empty(in_db)


def log_event(message: str, *, level: str = "info", **attributes: Any) -> None:
    safe_attributes = {
        key: _as_sentry_log_value(value) for key, value in attributes.items()
    }
    if level == "warning":
        sentry_logger.warning(message, **safe_attributes)
    else:
        sentry_logger.info(message, **safe_attributes)


def log_persistence_check(
    message: str,
    *,
    changes: dict[str, tuple[Any, Any]],
    before: dict[str, Any] | None = None,
    **attributes: Any,
) -> None:
    for field, value in (before or {}).items():
        attributes[f"{field}_before"] = value

    fields_not_persisted = [
        field
        for field, (in_memory, in_db) in changes.items()
        if not _values_match_or_both_empty(in_memory, in_db)
    ]

    for field, (in_memory, in_db) in changes.items():
        attributes[f"{field}_in_memory"] = in_memory
        attributes[f"{field}_persisted"] = in_db

    attributes["persisted_ok"] = not fields_not_persisted

    if fields_not_persisted:
        attributes["fields_not_persisted"] = fields_not_persisted

    log_event(
        message,
        level="warning" if fields_not_persisted else "info",
        **attributes,
    )


def db_values(instance: models.Model, *fields: str) -> dict[str, Any]:
    if hasattr(type(instance), "objects_including_archived"):
        objects = type(instance).objects_including_archived  # type: ignore[attr-defined]
    else:
        objects = type(instance).objects

    return objects.filter(pk=instance.pk).values(*fields).first() or {}


def in_memory_values(instance: models.Model, *fields: str) -> dict[str, Any]:
    snapshot: dict[str, Any] = {}
    for field in fields:
        value = getattr(instance, field)
        snapshot[field] = list(value) if isinstance(value, list) else value
    return snapshot


def exists_when_logging(queryset: models.QuerySet) -> bool:
    return queryset.exists()


def record_operation_outcome(record_type: str):
    def decorator(method):
        @wraps(method)
        def wrapper(self, *args, **kwargs):
            try:
                result = method(self, *args, **kwargs)
            except Exception:
                record_count_metric(
                    f"{method.__name__}.failed",
                    1,
                    attributes={"record_type": record_type},
                )
                raise
            record_count_metric(
                f"{method.__name__}.completed",
                1,
                attributes={"record_type": record_type},
            )
            return result

        return wrapper

    return decorator


def record_count_metric(
    name: str,
    value: float,
    unit: str | None = None,
    attributes: dict[str, Any] | None = None,
) -> None:
    sentry_sdk.metrics.count(name, value, unit=unit, attributes=attributes)


def record_distribution_metric(
    name: str,
    value: float,
    unit: str | None = None,
    attributes: dict[str, Any] | None = None,
) -> None:
    sentry_sdk.metrics.distribution(name, value, unit=unit, attributes=attributes)
