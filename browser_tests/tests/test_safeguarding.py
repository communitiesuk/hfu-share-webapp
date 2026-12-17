import pytest

from ..pages import HomePage, SafeguardingPage
from ..seeded_data import SeededAccommodationRequest
from .base import BrowserTest

AR_CHECKS_REQUIRED_THREE_GUESTS = SeededAccommodationRequest(
    id="browser-test-ar-00030",
    full_name="Marie Clayton and 2 others",
    accommodation_request_title=(
        "Marie Clayton and 2 others to 61 June mounta, CM7P 4LH"
    ),
    address="61 June mountain, Hobbiton",
    sponsor="Gerald Taylor (cdavies@example.org)",
)
AR_CHECKS_REQUIRED_TWO_GUESTS = SeededAccommodationRequest(
    id="browser-test-ar-00005",
    full_name="Reece Rice and 1 other",
    accommodation_request_title="Reece Rice and 1 other to 175 Adam point, W64 5XX",
    address="175 Adam points, Hobbiton",
    sponsor="Frank Bradley (luke65@example.net)",
)
AR_PASSED_ACCOMMODATION_EXISTS_CHECK = SeededAccommodationRequest(
    id="browser-test-ar-00023",
    full_name="Christian Ross and 1 other",
    accommodation_request_title=(
        "Christian Ross and 1 other to Studio 2 Mason, B2U 2WA"
    ),
    address="Studio 2 Mason cliffs, Hobbiton",
    sponsor="Nicholas Kirby (deborah26@example.net)",
)
AR_PASSED_ACCOMMODATION_SUITABLE_CHECK = SeededAccommodationRequest(
    id="browser-test-ar-00003",
    full_name="Megan Taylor and 2 others",
    accommodation_request_title="Megan Taylor and 2 others to 2 Wood mission, M6H 2YE",
    address="2 Wood mission, Hobbiton",
    sponsor="Margaret Richardson (cjones@example.org)",
)
AR_DEDUPLICATED_GUEST_PAIR = SeededAccommodationRequest(
    id="browser-test-ar-00042",
    full_name="Aimee Thompson",
    accommodation_request_title="Aimee Thompson to 170 Ann park, , B24 0DD",
    address="170 Ann park, Hobbiton",
    sponsor="Callum Dunn (clarkliam@example.org)",
)


def _record_heading(ar: SeededAccommodationRequest) -> str:
    return f"Accommodation request record for {ar.accommodation_request_title}"


def _edit_check_heading(check_name: str, ar: SeededAccommodationRequest) -> str:
    return f"Edit {check_name} check for {ar.address}"


@pytest.fixture(autouse=True)
def navigate_to_accommidation_request_page(home_page: HomePage):
    home_page.sign_in()

    home_page.click_on_card("Accommodation requests")

    home_page.assert_has_heading("Accommodation requests")


def _open_accommodation_request(
    safeguarding_page: SafeguardingPage, ar: SeededAccommodationRequest
):
    # the list paginates and a bare search ORs its tokens, so quote for one row;
    # quoting the guest names avoids the line break stored in some titles, and
    # the exact click skips the filter tag, whose name also carries the title
    safeguarding_page.search(f'"{ar.full_name}"')
    safeguarding_page.click_link(ar.accommodation_request_title, exact=True)


def _navigate_to_add_safeguarding_check(
    safeguarding_page: SafeguardingPage, guest: SeededAccommodationRequest
):
    _open_accommodation_request(safeguarding_page, guest)

    safeguarding_page.assert_has_heading(_record_heading(guest))

    safeguarding_page.assert_summary_list_item("Status", "Checks Required")

    safeguarding_page.click_link("Safeguarding checks")
    safeguarding_page.assert_has_secondary_heading("Safeguarding checks")

    safeguarding_page.assert_safeguarding_check_completion_check()

    safeguarding_page.click_link("Add safeguarding check")

    safeguarding_page.assert_has_heading(_record_heading(guest))

    safeguarding_page.assert_has_secondary_heading("Add safeguarding check", level=3)

    safeguarding_page.assert_fields_are_shown_or_hidden(
        check_type_form_shown=True,
    )

    safeguarding_page.assert_submit_buttons_enabled_or_disabled(
        cancel_link_enabled=True,
    )


class TestSafeguardingAccommodationSuitible(BrowserTest):
    def test_add_not_started_checks_basic_validation_and_navigation(
        self, safeguarding_page: SafeguardingPage
    ):
        _navigate_to_add_safeguarding_check(
            safeguarding_page, AR_CHECKS_REQUIRED_THREE_GUESTS
        )

        safeguarding_page.select_option_for_field(
            "Check type", "Accommodation suitable"
        )

        safeguarding_page.assert_fields_are_shown_or_hidden(
            check_type_form_shown=True,
            status_form_shown=True,
            accommodations_form_shown=True,
            comments_form_shown=True,
        )

        safeguarding_page.assert_submit_buttons_enabled_or_disabled(
            save_and_return_button_enabled=True,
            save_and_add_button_enabled=True,
            cancel_link_enabled=True,
        )

        safeguarding_page.save_and_return_button.click()

        safeguarding_page.assert_has_heading(
            _record_heading(AR_CHECKS_REQUIRED_THREE_GUESTS)
        )

        safeguarding_page.assert_has_secondary_heading(
            "Add safeguarding check", level=3
        )

        safeguarding_page.has_the_following_error_messages(
            "Accommodation is required for this check type."
        )
        safeguarding_page.field_has_error_message(
            "Accommodation", "Accommodation is required for this check type."
        )

        safeguarding_page.save_and_add_button.click()

        safeguarding_page.assert_has_heading(
            _record_heading(AR_CHECKS_REQUIRED_THREE_GUESTS)
        )

        safeguarding_page.assert_has_secondary_heading(
            "Add safeguarding check", level=3
        )

        safeguarding_page.has_the_following_error_messages(
            "Accommodation is required for this check type."
        )
        safeguarding_page.field_has_error_message(
            "Accommodation", "Accommodation is required for this check type."
        )

        safeguarding_page.cancel_link.click()

        safeguarding_page.assert_has_heading(
            _record_heading(AR_CHECKS_REQUIRED_THREE_GUESTS)
        )
        safeguarding_page.assert_has_secondary_heading("Safeguarding checks")

    def test_complete_a_passed_safeguarding_check(
        self, safeguarding_page: SafeguardingPage
    ):
        _navigate_to_add_safeguarding_check(
            safeguarding_page, AR_CHECKS_REQUIRED_THREE_GUESTS
        )

        # Accommodation suitable check
        safeguarding_page.select_option_for_field(
            "Check type", "Accommodation suitable"
        )

        safeguarding_page.assert_fields_are_shown_or_hidden(
            check_type_form_shown=True,
            status_form_shown=True,
            accommodations_form_shown=True,
            comments_form_shown=True,
        )

        safeguarding_page.select_option_for_field("Status", "Passed")

        safeguarding_page.select_option_for_field(
            "Accommodation", AR_CHECKS_REQUIRED_THREE_GUESTS.address
        )

        safeguarding_page.save_and_add_button.click()

        safeguarding_page.assert_has_notification(
            "Your changes have been saved", success_banner=True
        )
        safeguarding_page.assert_has_heading(
            _record_heading(AR_CHECKS_REQUIRED_THREE_GUESTS)
        )
        safeguarding_page.assert_has_secondary_heading(
            "Add safeguarding check", level=3
        )

        safeguarding_page.assert_safeguarding_check_completion_check(
            accommodation_suitable_check=(
                AR_CHECKS_REQUIRED_THREE_GUESTS.address,
                "Checks complete: Passed",
            )
        )

        # Accommodation exists check
        safeguarding_page.assert_fields_are_shown_or_hidden(
            check_type_form_shown=True,
        )

        safeguarding_page.select_option_for_field("Check type", "Accommodation exists")

        safeguarding_page.assert_fields_are_shown_or_hidden(
            check_type_form_shown=True,
            status_form_shown=True,
            accommodations_form_shown=True,
            comments_form_shown=True,
        )

        safeguarding_page.select_option_for_field("Status", "Passed")

        safeguarding_page.select_option_for_field(
            "Accommodation", AR_CHECKS_REQUIRED_THREE_GUESTS.address
        )

        safeguarding_page.save_and_add_button.click()

        safeguarding_page.assert_has_notification(
            "Your changes have been saved", success_banner=True
        )
        safeguarding_page.assert_has_heading(
            _record_heading(AR_CHECKS_REQUIRED_THREE_GUESTS)
        )
        safeguarding_page.assert_has_secondary_heading(
            "Add safeguarding check", level=3
        )

        safeguarding_page.assert_safeguarding_check_completion_check(
            accommodation_suitable_check=(
                AR_CHECKS_REQUIRED_THREE_GUESTS.address,
                "Checks complete: Passed",
            ),
            accommodation_exists_check=(
                AR_CHECKS_REQUIRED_THREE_GUESTS.address,
                "Checks complete: Passed",
            ),
        )

        # DBS check and Sponsor suitable check
        safeguarding_page.assert_fields_are_shown_or_hidden(
            check_type_form_shown=True,
        )

        safeguarding_page.select_option_for_field(
            "Check type", "DBS check and Sponsor suitable"
        )

        safeguarding_page.assert_fields_are_shown_or_hidden(
            check_type_form_shown=True,
            status_form_shown=True,
            sponsors_form_shown=True,
            comments_form_shown=True,
        )

        safeguarding_page.select_option_for_field("Status", "Passed")

        safeguarding_page.select_option_for_field(
            "Sponsor", AR_CHECKS_REQUIRED_THREE_GUESTS.sponsor
        )

        safeguarding_page.save_and_add_button.click()

        safeguarding_page.assert_has_notification(
            "Your changes have been saved", success_banner=True
        )
        safeguarding_page.assert_has_heading(
            _record_heading(AR_CHECKS_REQUIRED_THREE_GUESTS)
        )
        safeguarding_page.assert_has_secondary_heading(
            "Add safeguarding check", level=3
        )

        safeguarding_page.assert_safeguarding_check_completion_check(
            accommodation_suitable_check=(
                AR_CHECKS_REQUIRED_THREE_GUESTS.address,
                "Checks complete: Passed",
            ),
            accommodation_exists_check=(
                AR_CHECKS_REQUIRED_THREE_GUESTS.address,
                "Checks complete: Passed",
            ),
            dbs_check=(
                AR_CHECKS_REQUIRED_THREE_GUESTS.sponsor,
                "Checks complete: Passed",
            ),
        )

        # Guests have arrived in their accommodation
        safeguarding_page.assert_fields_are_shown_or_hidden(
            check_type_form_shown=True,
        )

        safeguarding_page.select_option_for_field(
            "Check type", "Guests have arrived in their accommodation"
        )

        safeguarding_page.assert_fields_are_shown_or_hidden(
            check_type_form_shown=True,
            status_form_shown=True,
            comments_form_shown=True,
        )

        safeguarding_page.select_option_for_field("Status", "Passed")

        safeguarding_page.save_and_return_button.click()

        safeguarding_page.assert_has_notification(
            "Your changes have been saved", success_banner=True
        )
        safeguarding_page.assert_has_heading(
            _record_heading(AR_CHECKS_REQUIRED_THREE_GUESTS)
        )
        safeguarding_page.assert_has_secondary_heading("Safeguarding checks")

        safeguarding_page.assert_safeguarding_check_completion_check(
            accommodation_suitable_check=(
                AR_CHECKS_REQUIRED_THREE_GUESTS.address,
                "Checks complete: Passed",
            ),
            accommodation_exists_check=(
                AR_CHECKS_REQUIRED_THREE_GUESTS.address,
                "Checks complete: Passed",
            ),
            dbs_check=(
                AR_CHECKS_REQUIRED_THREE_GUESTS.sponsor,
                "Checks complete: Passed",
            ),
            guests_have_arrived_check=(
                AR_CHECKS_REQUIRED_THREE_GUESTS.full_name,
                "Edit Guests have arrived in their accommodation check for "
                f"{AR_CHECKS_REQUIRED_THREE_GUESTS.full_name}",
                "Checks complete: Passed",
            ),
        )

        safeguarding_page.click_link("Overview")
        safeguarding_page.assert_has_secondary_heading("Overview")

        safeguarding_page.assert_summary_list_item("Status", "Checks Completed")

    def test_move_a_safeguarding_check_to_in_progress(
        self, safeguarding_page: SafeguardingPage
    ):
        _navigate_to_add_safeguarding_check(
            safeguarding_page, AR_CHECKS_REQUIRED_TWO_GUESTS
        )

        # Accommodation suitable check
        safeguarding_page.select_option_for_field(
            "Check type", "Accommodation suitable"
        )

        safeguarding_page.assert_fields_are_shown_or_hidden(
            check_type_form_shown=True,
            status_form_shown=True,
            accommodations_form_shown=True,
            comments_form_shown=True,
        )

        safeguarding_page.select_option_for_field("Status", "Passed")

        safeguarding_page.select_option_for_field(
            "Accommodation", AR_CHECKS_REQUIRED_TWO_GUESTS.address
        )

        safeguarding_page.save_and_return_button.click()

        safeguarding_page.assert_has_notification(
            "Your changes have been saved", success_banner=True
        )
        safeguarding_page.assert_has_heading(
            _record_heading(AR_CHECKS_REQUIRED_TWO_GUESTS)
        )
        safeguarding_page.assert_has_secondary_heading("Safeguarding checks")

        safeguarding_page.assert_safeguarding_check_completion_check(
            accommodation_suitable_check=(
                AR_CHECKS_REQUIRED_TWO_GUESTS.address,
                _edit_check_heading(
                    "Accommodation suitable", AR_CHECKS_REQUIRED_TWO_GUESTS
                ),
                "Checks complete: Passed",
            ),
        )

        safeguarding_page.click_link("Overview")
        safeguarding_page.assert_has_secondary_heading("Overview")

        safeguarding_page.assert_summary_list_item(
            "Status", "Checks Partially Completed"
        )

    def test_edit_a_check_and_make_it_failed(self, safeguarding_page: SafeguardingPage):
        _open_accommodation_request(
            safeguarding_page, AR_PASSED_ACCOMMODATION_EXISTS_CHECK
        )

        safeguarding_page.assert_has_heading(
            _record_heading(AR_PASSED_ACCOMMODATION_EXISTS_CHECK)
        )

        safeguarding_page.assert_summary_list_item(
            "Status", "Checks Partially Completed"
        )

        safeguarding_page.click_link("Safeguarding checks")
        safeguarding_page.assert_has_secondary_heading("Safeguarding checks")

        safeguarding_page.assert_safeguarding_check_completion_check(
            accommodation_exists_check=(
                AR_PASSED_ACCOMMODATION_EXISTS_CHECK.address,
                _edit_check_heading(
                    "Accommodation exists", AR_PASSED_ACCOMMODATION_EXISTS_CHECK
                ),
                "Checks complete: Passed",
            ),
        )

        safeguarding_page.click_link(
            _edit_check_heading(
                "Accommodation exists", AR_PASSED_ACCOMMODATION_EXISTS_CHECK
            )
        )

        safeguarding_page.assert_has_heading(
            _record_heading(AR_PASSED_ACCOMMODATION_EXISTS_CHECK)
        )

        safeguarding_page.assert_has_secondary_heading(
            "Edit safeguarding check", level=3
        )

        safeguarding_page.assert_safeguarding_check_completion_check(
            accommodation_exists_check=(
                AR_PASSED_ACCOMMODATION_EXISTS_CHECK.address,
                "Checks complete: Passed",
            ),
        )

        safeguarding_page.select_option_for_field("Status", "Failed")

        safeguarding_page.assert_fields_are_shown_or_hidden(
            check_type_form_shown=True,
            status_form_shown=True,
            accommodation_exists_failure_form_shown=True,
            accommodations_form_shown=True,
            comments_form_shown=True,
        )

        safeguarding_page.select_option_for_field(
            "AR exists Failure reason", "This is not a residential address"
        )

        safeguarding_page.enter_text_into_form_field(
            "Comments", "I think it may be next door"
        )

        safeguarding_page.save_and_return_button.click()

        safeguarding_page.assert_has_notification(
            "Your changes have been saved", success_banner=True
        )
        safeguarding_page.assert_has_heading(
            _record_heading(AR_PASSED_ACCOMMODATION_EXISTS_CHECK)
        )
        safeguarding_page.assert_has_secondary_heading("Safeguarding checks")

        safeguarding_page.assert_safeguarding_check_completion_check(
            accommodation_exists_check=(
                AR_PASSED_ACCOMMODATION_EXISTS_CHECK.address,
                _edit_check_heading(
                    "Accommodation exists", AR_PASSED_ACCOMMODATION_EXISTS_CHECK
                ),
                "This is not a residential address",
                "I think it may be next door",
                "Checks complete: Failed",
            ),
        )

        safeguarding_page.click_link("Overview")
        safeguarding_page.assert_has_secondary_heading("Overview")

        safeguarding_page.assert_summary_list_item("Status", "Some Checks Failed")

    def test_try_adding_existing_check(self, safeguarding_page: SafeguardingPage):
        _open_accommodation_request(
            safeguarding_page, AR_PASSED_ACCOMMODATION_SUITABLE_CHECK
        )

        safeguarding_page.assert_has_heading(
            _record_heading(AR_PASSED_ACCOMMODATION_SUITABLE_CHECK)
        )

        safeguarding_page.assert_summary_list_item(
            "Status", "Checks Partially Completed"
        )

        safeguarding_page.click_link("Safeguarding checks")
        safeguarding_page.assert_has_secondary_heading("Safeguarding checks")

        safeguarding_page.assert_safeguarding_check_completion_check(
            accommodation_suitable_check=(
                AR_PASSED_ACCOMMODATION_SUITABLE_CHECK.address,
                _edit_check_heading(
                    "Accommodation suitable",
                    AR_PASSED_ACCOMMODATION_SUITABLE_CHECK,
                ),
                "Checks complete: Passed",
            ),
        )

        safeguarding_page.click_link("Add safeguarding check")

        safeguarding_page.assert_has_heading(
            _record_heading(AR_PASSED_ACCOMMODATION_SUITABLE_CHECK)
        )

        safeguarding_page.assert_has_secondary_heading(
            "Add safeguarding check", level=3
        )

        safeguarding_page.assert_fields_are_shown_or_hidden(
            check_type_form_shown=True,
        )

        safeguarding_page.assert_safeguarding_check_completion_check(
            accommodation_suitable_check=(
                AR_PASSED_ACCOMMODATION_SUITABLE_CHECK.address,
                "Checks complete: Passed",
            ),
        )

        safeguarding_page.select_option_for_field(
            "Check type", "Accommodation suitable"
        )

        safeguarding_page.assert_fields_are_shown_or_hidden(
            check_type_form_shown=True,
            status_form_shown=True,
            accommodations_form_shown=True,
            comments_form_shown=True,
        )

        safeguarding_page.select_option_for_field("Status", "Passed")

        safeguarding_page.select_option_for_field(
            "Accommodation", AR_PASSED_ACCOMMODATION_SUITABLE_CHECK.address
        )

        safeguarding_page.save_and_add_button.click()

        safeguarding_page.assert_has_heading(
            _record_heading(AR_PASSED_ACCOMMODATION_SUITABLE_CHECK)
        )

        safeguarding_page.assert_has_secondary_heading(
            "Add safeguarding check", level=3
        )

        safeguarding_page.has_the_following_error_messages(
            "This check already exists. Please edit the existing check instead."
        )

        safeguarding_page.cancel_link.click()

        safeguarding_page.assert_has_heading(
            _record_heading(AR_PASSED_ACCOMMODATION_SUITABLE_CHECK)
        )
        safeguarding_page.assert_has_secondary_heading("Safeguarding checks")

    def test_javascript_functionality_accommodation_exists(
        self, safeguarding_page: SafeguardingPage
    ):
        _navigate_to_add_safeguarding_check(
            safeguarding_page, AR_DEDUPLICATED_GUEST_PAIR
        )

        # Accommodation Exists Failed
        safeguarding_page.select_option_for_field("Check type", "Accommodation exists")

        safeguarding_page.assert_fields_are_shown_or_hidden(
            check_type_form_shown=True,
            status_form_shown=True,
            accommodations_form_shown=True,
            comments_form_shown=True,
        )

        safeguarding_page.assert_submit_buttons_enabled_or_disabled(
            save_and_return_button_enabled=True,
            save_and_add_button_enabled=True,
            cancel_link_enabled=True,
        )

        safeguarding_page.select_option_for_field("Status", "Failed")

        safeguarding_page.assert_fields_are_shown_or_hidden(
            check_type_form_shown=True,
            status_form_shown=True,
            accommodation_exists_failure_form_shown=True,
            accommodations_form_shown=True,
            comments_form_shown=True,
        )

        # Accommodation Exists Passed
        safeguarding_page.select_option_for_field("Status", "Passed")

        safeguarding_page.assert_fields_are_shown_or_hidden(
            check_type_form_shown=True,
            status_form_shown=True,
            accommodations_form_shown=True,
            comments_form_shown=True,
        )

        # Sponsor DBS Passed
        safeguarding_page.select_option_for_field(
            "Check type", "DBS check and Sponsor suitable"
        )

        safeguarding_page.assert_fields_are_shown_or_hidden(
            check_type_form_shown=True,
            status_form_shown=True,
            sponsors_form_shown=True,
            sponsor_dbs_passed_form_shown=True,
            comments_form_shown=True,
        )

    def test_javascript_functionality_dbs_visibility(
        self, safeguarding_page: SafeguardingPage
    ):
        _navigate_to_add_safeguarding_check(
            safeguarding_page, AR_DEDUPLICATED_GUEST_PAIR
        )

        # Sponsor DBS Passed
        safeguarding_page.select_option_for_field(
            "Check type", "DBS check and Sponsor suitable"
        )

        safeguarding_page.assert_fields_are_shown_or_hidden(
            check_type_form_shown=True,
            status_form_shown=True,
            sponsors_form_shown=True,
            comments_form_shown=True,
        )

        # Sponsor DBS No longer required
        safeguarding_page.select_option_for_field("Status", "No longer needed")

        safeguarding_page.assert_fields_are_shown_or_hidden(
            check_type_form_shown=True,
            status_form_shown=True,
            sponsors_form_shown=True,
            comments_form_shown=True,
        )

        # Sponsor DBS Failed
        safeguarding_page.select_option_for_field("Status", "Failed")

        safeguarding_page.assert_fields_are_shown_or_hidden(
            check_type_form_shown=True,
            status_form_shown=True,
            sponsor_dbs_failure_form_shown=True,
            sponsors_form_shown=True,
            comments_form_shown=True,
        )

        safeguarding_page.field_has_hint_text(
            "Comments",
            "You can add any reason for the option you selected, if needed. "
            "The text you enter should be short and clear. (optional)",
        )

        # Sponsor DBS Failed - Sponsor not suitable
        safeguarding_page.select_option_for_field(
            "Sponsor DBS Failure reason", "Sponsor is not suitable - other reasons"
        )

        safeguarding_page.field_has_hint_text(
            "Comments",
            "You must add a reason if you select ‘Sponsor is not suitable - "
            "other reasons’ from the list for UKVI to review the comments. "
            "For any other reason selected adding a comment is optional.",
        )

        safeguarding_page.save_and_return_button.click()

        safeguarding_page.has_the_following_error_messages("You must enter a reason.")
        safeguarding_page.field_has_error_message(
            "Comments", "You must enter a reason."
        )
        safeguarding_page.select_option_for_field(
            "Sponsor DBS Failure reason", "DBS check failed"
        )

        safeguarding_page.field_has_hint_text(
            "Comments",
            "You can add any reason for the option you selected, if needed. "
            "The text you enter should be short and clear. (optional)",
        )

        safeguarding_page.assert_page_has_no_error_messages()
        safeguarding_page.field_has_no_error_message("Comments")

    def test_javascript_functionality_dbs_error_messages(
        self, safeguarding_page: SafeguardingPage
    ):
        _navigate_to_add_safeguarding_check(
            safeguarding_page, AR_DEDUPLICATED_GUEST_PAIR
        )

        safeguarding_page.select_option_for_field(
            "Check type", "DBS check and Sponsor suitable"
        )

        safeguarding_page.assert_fields_are_shown_or_hidden(
            check_type_form_shown=True,
            status_form_shown=True,
            sponsors_form_shown=True,
            comments_form_shown=True,
        )

        safeguarding_page.select_option_for_field("Status", "Failed")

        safeguarding_page.assert_fields_are_shown_or_hidden(
            check_type_form_shown=True,
            status_form_shown=True,
            sponsor_dbs_failure_form_shown=True,
            sponsors_form_shown=True,
            comments_form_shown=True,
        )

        safeguarding_page.select_option_for_field(
            "Sponsor DBS Failure reason", "DBS check failed"
        )

        safeguarding_page.field_has_hint_text(
            "Comments",
            "You can add any reason for the option you selected, if needed. "
            "The text you enter should be short and clear. (optional)",
        )

        safeguarding_page.save_and_return_button.click()

        safeguarding_page.has_the_following_error_messages(
            "Sponsor is required for this check type."
        )
        safeguarding_page.field_has_error_message(
            "Sponsor", "Sponsor is required for this check type."
        )

        safeguarding_page.select_option_for_field(
            "Sponsor DBS Failure reason", "Sponsor is not suitable - other reasons"
        )

        safeguarding_page.field_has_hint_text(
            "Comments",
            "You must add a reason if you select ‘Sponsor is not suitable - "
            "other reasons’ from the list for UKVI to review the comments. "
            "For any other reason selected adding a comment is optional.",
        )

        safeguarding_page.save_and_return_button.click()

        safeguarding_page.has_the_following_error_messages(
            "Sponsor is required for this check type.", "You must enter a reason."
        )

        safeguarding_page.field_has_error_message(
            "Sponsor", "Sponsor is required for this check type."
        )
        safeguarding_page.field_has_error_message(
            "Comments", "You must enter a reason."
        )

        safeguarding_page.select_option_for_field(
            "Sponsor DBS Failure reason",
            "This person has not consented to being a sponsor",
        )

        safeguarding_page.field_has_hint_text(
            "Comments",
            "You can add any reason for the option you selected, if needed. "
            "The text you enter should be short and clear. (optional)",
        )

        safeguarding_page.save_and_return_button.click()

        safeguarding_page.has_the_following_error_messages(
            "Sponsor is required for this check type.",
        )

        safeguarding_page.field_has_error_message(
            "Sponsor", "Sponsor is required for this check type."
        )
        safeguarding_page.field_has_no_error_message("Comments")
