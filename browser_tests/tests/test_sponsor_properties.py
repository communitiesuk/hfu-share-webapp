from datetime import date

import pytest

from ..helpers import age_today
from ..pages import HomePage
from .base import BrowserTest

# Stable seeded sponsor no other test mutates. Locks the position and value of
# every Overview and Properties tab property.
SPONSOR_ID = "browser-test-sponsor-00001"
DATE_OF_BIRTH = date(1964, 5, 11)
RECORD_HEADING = "Sponsor and host record for Josephine Smith"

# Overview tab, top to bottom.
OVERVIEW_PROPERTIES = (
    ("First name", "Josephine"),
    ("Last name", "Smith"),
    ("Date of birth", "11 May 1964"),
    ("Sex", "Male"),
    ("Email", "gprice@example.org"),
    ("Phone number", "(0306)9990818"),
    ("Relationship status", "No value"),
    ("DBS check status", "Not started"),
    ("Passport number", "A9XKTCHS3"),
    ("Host", "No"),
    ("Sponsor", "Yes"),
)

# Properties tab, top to bottom (two columns, read left then right).
PROPERTIES_TAB_PROPERTIES = (
    ("Adverse hit", "No value"),
    ("Age", str(age_today(DATE_OF_BIRTH))),
    ("Comments", "No value"),
    ("Created date", "No value"),
    ("Date of birth", "11 May 1964"),
    ("Edited in app", "Yes"),
    ("Email address", "gprice@example.org"),
    ("Expiry date ID", "No value"),
    ("Family situation", "No value"),
    ("First name", "Josephine"),
    ("Flag unsuitable", "No"),
    ("Full name", "Josephine Smith"),
    ("GWF", "No value"),
    ("Has background check", "No value"),
    ("Has identity card", "No value"),
    ("EOI host", "No"),
    ("Hosting duration", "15"),
    ("ID", "browser-test-sponsor-00001"),
    ("Individual or Organisation", "No value"),
    ("Is available for rematch", "Yes"),
    ("Is editable", "Yes"),
    ("Is person of interest", "No value"),
    ("Is principal", "Yes"),
    ("Issue date ID", "No value"),
    ("Issuing authority of ID", "No value"),
    ("Last name", "Smith"),
    ("Last updated date", "26 May 2024 at 2:45pm"),
    ("National identity card number", "No value"),
    ("Nationality", "No value"),
    ("Notional data", "No value"),
    ("Organization name", "No value"),
    ("Organization type", "No value"),
    ("Other nationalities", "No"),
    ("Passport number", "A9XKTCHS3"),
    ("Phone number", "(0306)9990818"),
    ("Previous ID", "No value"),
    ("Requested checks latest date", "15 December 2024 at 2:07pm"),
    ("Residential postcodes", "S5 1AT"),
    ("Response ID", "No value"),
    ("Sex", "Male"),
    ("Source", "No value"),
    ("Sponsor", "Yes"),
    ("Sponsor status", "No value"),
    ("Sponsor type", "Individual"),
    ("Sponsorship certification application number", "No value"),
    ("Survey response", "No value"),
    ("Unique application number (UAN)", "1313-0000-00000001"),
    ("Unsubscribed", "No value"),
)


@pytest.fixture
def sponsor_page(home_page: HomePage) -> HomePage:
    home_page.sign_in()
    home_page.goto(f"/sponsors/{SPONSOR_ID}/overview")
    home_page.assert_has_heading(RECORD_HEADING)
    return home_page


class TestSponsorProperties(BrowserTest):
    def test_overview_tab_shows_properties_in_order(
        self, sponsor_page: HomePage
    ) -> None:
        sponsor_page.assert_summary_list(*OVERVIEW_PROPERTIES)

    def test_properties_tab_shows_properties_in_order(
        self, sponsor_page: HomePage
    ) -> None:
        sponsor_page.click_record_tab("Properties")
        sponsor_page.assert_has_secondary_heading("Properties")
        sponsor_page.assert_summary_list(*PROPERTIES_TAB_PROPERTIES)
