from dataclasses import dataclass
from datetime import date
from typing import Any, Callable, TypeVar, overload

T = TypeVar("T")


@dataclass
class LinkedRecordData:
    """Values to construct a link to the object's details page."""

    view_name: str
    id: Any
    title: str
    status_type: str | None = None
    status: str | None = None

    def __post_init__(self) -> None:
        self.title = self.title or "Unknown"


def build_full_name(
    first_name: str | None, family_name: str | None, default_value: str | T = "Unknown"
) -> str | T:
    name = f"{first_name or ''} {family_name or ''}".strip()
    return name or default_value


def calculate_age(dob: date | None) -> int | None:
    if dob is None:
        return None

    today = date.today()
    return today.year - dob.year - ((today.month, today.day) < (dob.month, dob.day))


def _calculate_age_extrema(extrema_func, people) -> int | None:
    return extrema_func(
        (person.age for person in people if person.age is not None), default=None
    )


def calculate_min_age(people) -> int | None:
    return _calculate_age_extrema(min, people)


def calculate_max_age(people) -> int | None:
    return _calculate_age_extrema(max, people)


class DerivedProperty(property):
    # marks a derived attribute as part of the record's displayed data, so the
    # field walks that only see `_meta` fields can find it and label it
    def __init__(
        self,
        fget: Callable[[Any], Any] | None = None,
        fset: Callable[[Any, Any], None] | None = None,
        fdel: Callable[[Any], None] | None = None,
        doc: str | None = None,
        *,
        verbose_name: str | None = None,
    ) -> None:
        super().__init__(fget, fset, fdel, doc)
        self._verbose_name = verbose_name

    def __set_name__(self, owner: type, name: str) -> None:
        # typeshed doesn't list property.__set_name__ yet, but 3.13 has it
        super().__set_name__(owner, name)  # type: ignore[misc]
        # same default as Django's Field.set_attributes_from_name
        self.verbose_name = self._verbose_name or name.replace("_", " ")


@overload
def derived_property(verbose_name: Callable[[Any], Any], /) -> DerivedProperty: ...


@overload
def derived_property(
    verbose_name: str | None = None, /
) -> Callable[[Callable[[Any], Any]], DerivedProperty]: ...


def derived_property(
    verbose_name: str | Callable[[Any], Any] | None = None, /
) -> DerivedProperty | Callable[[Callable[[Any], Any]], DerivedProperty]:
    # supports bare `@derived_property` as well as `@derived_property("Label")`
    if callable(verbose_name):
        return DerivedProperty(verbose_name)

    def wrap(fget: Callable[[Any], Any]) -> DerivedProperty:
        return DerivedProperty(fget, verbose_name=verbose_name)

    return wrap


def derived_properties(model: type) -> dict[str, str]:
    found: dict[str, str] = {}
    for klass in reversed(model.__mro__):
        for name, attribute in vars(klass).items():
            if isinstance(attribute, DerivedProperty):
                found[name] = attribute.verbose_name
    return found
