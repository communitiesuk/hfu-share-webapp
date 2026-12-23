from datetime import date

import pytest

from ..helpers import age_today
from ..pages import HomePage
from .base import BrowserTest

# Stable seeded guest no other test mutates. Locks the position and value of
# every Overview and Properties tab property.
GUEST_ID = "browser-test-person-00001"
DATE_OF_BIRTH = date(1983, 7, 24)
RECORD_HEADING = "Guest record for Jade Smith"

# Overview tab, top to bottom.
OVERVIEW_PROPERTIES = (
    ("First name", "Jade"),
    ("Last name", "Smith"),
    ("Date of birth", "24 July 1983"),
    ("Eligible child (UAM)", "No value"),
    ("Sex", "Male"),
    ("Email address", "andrew46@example.net"),
    ("Phone number", "+441914960670"),
    ("Passport number", "B3ALSWEBT"),
    ("Disability flag", "No value"),
    ("Latest visa status", "Arrived"),
    ("First arrival date", "No value"),
    ("Latest arrival date", "No value"),
    ("Latest visa application date", "No value"),
    ("Unique application number (UAN)", "1313-0000-00000001"),
    ("Global web form number (GWF)", "No value"),
)

# Properties tab, top to bottom (two columns, read left then right).
PROPERTIES_TAB_PROPERTIES = (
    ("Adverse rematch", "No value"),
    ("Age", str(age_today(DATE_OF_BIRTH))),
    ("Can be contacted by phone", "No value"),
    ("Created at", "No value"),
    ("Created by", "No value"),
    ("Date of birth", "24 July 1983"),
    ("Disability flag", "No value"),
    ("Earliest issued visa decision date", "No value"),
    ("Edited in app", "Yes"),
    ("Eligible child (UAM)", "No value"),
    ("Eligible child (UAM) edited time", "No value"),
    ("Email address", "andrew46@example.net"),
    ("Email after decision", "No value"),
    ("Email for decision", "No value"),
    ("Email for questions", "No value"),
    ("First arrival date", "No value"),
    ("First arrival port code", "No value"),
    ("First arrival port name", "No value"),
    ("First name", "Jade"),
    ("Global web form number (GWF)", "No value"),
    ("ID", "browser-test-person-00001"),
    ("Is principal", "Yes"),
    ("Last edited at", "No value"),
    ("Last edited by", "No value"),
    ("Last name", "Smith"),
    ("Latest arrival date", "No value"),
    ("Latest visa application date", "No value"),
    ("Latest visa status", "Arrived"),
    ("Nationality", "No value"),
    ("Notional data", "No value"),
    ("Passport number", "B3ALSWEBT"),
    ("Phone number", "+441914960670"),
    ("Previous group ID", "No value"),
    ("Previous group leaving times", "No value"),
    ("Primary application numbers", "No value"),
    ("Sex", "Male"),
    ("Source", "No value"),
    ("Sponsorship certification application number", "No value"),
    ("Title", "No value"),
    ("Travelling to UK", "No value"),
    ("Unique application number (UAN)", "1313-0000-00000001"),
    ("Ukraine Permission Extension (UPE) visa status", "UPE visa accepted"),
    ("Viewer group names", "No value"),
    ("Visa application date", "No value"),
    ("Visa application dates", "No value"),
    ("Visa decision date", "No value"),
    ("Wheelchair required", "No value"),
)


@pytest.fixture
def guest_page(home_page: HomePage) -> HomePage:
    home_page.sign_in()
    home_page.goto(f"/guests/{GUEST_ID}/overview")
    home_page.assert_has_heading(RECORD_HEADING)
    return home_page


class TestGuestProperties(BrowserTest):
    def test_overview_tab_shows_properties_in_order(self, guest_page: HomePage) -> None:
        guest_page.assert_summary_list(*OVERVIEW_PROPERTIES)

    def test_properties_tab_shows_properties_in_order(
        self, guest_page: HomePage
    ) -> None:
        guest_page.click_record_tab("Properties")
        guest_page.assert_has_secondary_heading("Properties")
        guest_page.assert_summary_list(*PROPERTIES_TAB_PROPERTIES)
