from unittest import mock

from django.db import DatabaseError
from django.utils.dateparse import parse_datetime

from ontology.admin_actions import (
    fix_null_array_for_las,
    process_single_accommodation_exists_check,
    process_single_accommodation_suitable_check,
    process_single_sponsor_check,
    process_update_guest_titles,
    rebuild_accommodation_request_title,
)
from ontology.models import (
    CheckType,
    DevCheckV2,
    MvAccommodationRequest,
    MvPerson,
    SafeguardingReferral,
)
from ontology.tests.factories import (
    AccommodationMasterRecordFactory,
    DevCheckV2Factory,
    MvAccommodationFactory,
    MvAccommodationRequestFactory,
    MvPersonFactory,
    MvVolunteerFactory,
    SponsorMasterRecordFactory,
)
from test_utils.base import BaseTestCase


class ProcessSingleSponsorCheckTest(BaseTestCase):
    def test_it_wont_process_incorrect_date(self):
        sponsor = MvVolunteerFactory(is_principal=False)
        check = DevCheckV2Factory(
            check_type=CheckType.objects.get(id=CheckType.Id.SPONSOR_DBS),
            create_at=None,
        )
        check.sponsor.add(sponsor)

        messages = process_single_sponsor_check(check)

        self.assertEqual(f"[{check.id}]: Missing create_at date", messages[-1])

    def test_it_wont_process_pre_live_checks(self):
        sponsor = MvVolunteerFactory(is_principal=False)
        check = DevCheckV2Factory(
            check_type=CheckType.objects.get(id=CheckType.Id.SPONSOR_DBS),
            create_at=parse_datetime("2025-08-14T23:59:59Z"),
        )
        check.sponsor.add(sponsor)

        messages = process_single_sponsor_check(check)

        self.assertEqual(
            f"[{check.id}]: Created before share 'Go Live' date", messages[-1]
        )

    def test_it_wont_process_pre_live_checks_even_if_only_a_second_before(self):
        sponsor = MvVolunteerFactory(is_principal=False)
        check = DevCheckV2Factory(
            check_type=CheckType.objects.get(id=CheckType.Id.SPONSOR_DBS),
            create_at=parse_datetime("2025-09-14T23:59:59Z"),
        )
        check.sponsor.add(sponsor)

        messages = process_single_sponsor_check(check)

        self.assertEqual(
            f"[{check.id}]: Created before share 'Go Live' date", messages[-1]
        )

    def test_it_wont_process_check_without_master_record(self):
        sponsor = MvVolunteerFactory(is_principal=False)
        check = DevCheckV2Factory(
            check_type=CheckType.objects.get(id=CheckType.Id.SPONSOR_DBS),
            create_at=parse_datetime("2025-10-15T12:00:00Z"),
        )
        check.sponsor.add(sponsor)

        messages = process_single_sponsor_check(check)

        expected_message = (
            f"[{check.id}]:Sponsor with id={sponsor.id} marked with "
            "is_principal=False but is missing a SponsorMasterRecord"
        )

        self.assertEqual(expected_message, messages[-1])

    def test_it_wont_process_check_with_broken_master_records(self):
        sponsor_1 = MvVolunteerFactory(is_principal=False)
        sponsor_2 = MvVolunteerFactory(is_principal=False)
        check = DevCheckV2Factory(
            check_type=CheckType.objects.get(id=CheckType.Id.SPONSOR_DBS),
            create_at=parse_datetime("2025-10-15T12:00:00Z"),
        )
        check.sponsor.add(sponsor_1)

        master_record = SponsorMasterRecordFactory(principal_record_id=None)
        master_record.sponsors.set([sponsor_1, sponsor_2])

        messages = process_single_sponsor_check(check)

        expected_message = (
            f"[{check.id}]: SponsorMasterRecord with id="
            f"{master_record.record_id} has no principal sponsor"
        )

        self.assertEqual(expected_message, messages[-1])

    def test_process_single_sponsor_check_for_passed_check(self):
        # Passed check scenario
        sponsor_1 = MvVolunteerFactory(is_principal=False)
        sponsor_2 = MvVolunteerFactory(is_principal=False)
        sponsor_3 = MvVolunteerFactory(is_principal=True)
        master_record = SponsorMasterRecordFactory(principal_record_id=sponsor_3.id)
        master_record.sponsors.set([sponsor_1, sponsor_2])

        # Passed check
        check = DevCheckV2Factory(
            check_type=CheckType.objects.get(id=CheckType.Id.SPONSOR_DBS),
            check_status=DevCheckV2.CheckStatus.PASSED,
            create_at=parse_datetime("2025-10-01T12:00:00Z"),
        )
        check.sponsor.add(sponsor_1)

        self.assertEqual(sponsor_1.checks.count(), 1)
        self.assertEqual(sponsor_3.checks.count(), 0)

        messages = process_single_sponsor_check(check)

        # duplicate record still has the check
        self.assertEqual(sponsor_1.checks.count(), 1)
        # principal record has now a check too
        self.assertEqual(sponsor_3.checks.count(), 1)

        id = check.id
        self.assertEqual(
            f"[{id}]: Start - Solving check on duplicate record", messages[0]
        )
        self.assertEqual(
            f"[{id}]: End - Solving check on duplicate record", messages[-1]
        )

    def test_it_wont_raise_escalation_if_missing_ar_link(self):
        sponsor_1 = MvVolunteerFactory(is_principal=False)
        sponsor_2 = MvVolunteerFactory(is_principal=False)
        sponsor_3 = MvVolunteerFactory(is_principal=True)
        master_record = SponsorMasterRecordFactory(principal_record_id=sponsor_3.id)
        master_record.sponsors.set([sponsor_1, sponsor_2])

        # Failed check
        check = DevCheckV2Factory(
            check_type=CheckType.objects.get(id=CheckType.Id.SPONSOR_DBS),
            check_status=DevCheckV2.CheckStatus.FAILED,
            create_at=parse_datetime("2025-10-01T12:00:00Z"),
        )
        check.sponsor.add(sponsor_1)

        person = MvPersonFactory(accommodation_request=None)
        # Unlinked AR
        MvAccommodationRequestFactory(person_id=[person.id])

        self.assertEqual(sponsor_1.checks.count(), 1)
        self.assertEqual(sponsor_3.checks.count(), 0)
        self.assertEqual(SafeguardingReferral.objects.count(), 0)

        messages = process_single_sponsor_check(check)

        # duplicate record still has the check
        self.assertEqual(sponsor_1.checks.count(), 1)
        # principal record has now a check too
        self.assertEqual(sponsor_3.checks.count(), 1)
        # Escalation created
        self.assertEqual(SafeguardingReferral.objects.count(), 0)

        new_check = sponsor_3.checks.first()
        expected_message = (
            f"[{check.id}]: Escalation not raised for new failed "
            f"check with id={new_check.id} linked against principal"
            f" sponsor with id={sponsor_3.id}. Principal "
            "sponsor not attached to any ARs"
        )

        self.assertEqual(expected_message, messages[-1])

    def test_process_single_sponsor_check_for_failed_check(self):
        sponsor_1 = MvVolunteerFactory(is_principal=False)
        sponsor_2 = MvVolunteerFactory(is_principal=False)
        sponsor_3 = MvVolunteerFactory(is_principal=True)
        master_record = SponsorMasterRecordFactory(principal_record_id=sponsor_3.id)
        master_record.sponsors.set([sponsor_1, sponsor_2])

        # Failed check
        check = DevCheckV2Factory(
            check_type=CheckType.objects.get(id=CheckType.Id.SPONSOR_DBS),
            check_status=DevCheckV2.CheckStatus.FAILED,
            create_at=parse_datetime("2025-10-01T12:00:00Z"),
        )
        check.sponsor.add(sponsor_1)

        person = MvPersonFactory(accommodation_request=None)
        MvAccommodationRequestFactory(primary_sponsor=sponsor_3, person_id=[person.id])

        self.assertEqual(sponsor_1.checks.count(), 1)
        self.assertEqual(sponsor_3.checks.count(), 0)
        self.assertEqual(SafeguardingReferral.objects.count(), 0)

        messages = process_single_sponsor_check(check)

        # duplicate record still has the check
        self.assertEqual(sponsor_1.checks.count(), 1)
        # principal record has now a check too
        self.assertEqual(sponsor_3.checks.count(), 1)
        # Escalation created
        self.assertEqual(SafeguardingReferral.objects.count(), 1)
        # Escalated check is against the right person
        escalated_check = SafeguardingReferral.objects.first()
        self.assertEqual(escalated_check.person.id, person.id)

        id = check.id
        self.assertEqual(
            f"[{id}]: Start - Solving check on duplicate record", messages[0]
        )
        self.assertEqual(
            f"[{id}]: End - Solving check on duplicate record", messages[-1]
        )

    def test_process_single_sponsor_check_wont_duplicate_check_if_exists_already(self):
        sponsor_1 = MvVolunteerFactory(is_principal=False)
        sponsor_2 = MvVolunteerFactory(is_principal=False)
        sponsor_3 = MvVolunteerFactory(is_principal=True)
        master_record = SponsorMasterRecordFactory(principal_record_id=sponsor_3.id)
        master_record.sponsors.set([sponsor_1, sponsor_2])

        self.devcheck_7 = DevCheckV2Factory(
            check_type=CheckType.objects.get(id=CheckType.Id.SPONSOR_DBS),
            check_status=DevCheckV2.CheckStatus.PASSED,
            create_at=parse_datetime("2025-10-01T12:00:00Z"),
        )
        self.devcheck_7.sponsor.add(sponsor_1)

        self.devcheck_8 = DevCheckV2Factory(
            check_type=CheckType.objects.get(id=CheckType.Id.SPONSOR_DBS),
        )
        self.devcheck_8.sponsor.add(sponsor_3)

        self.assertEqual(sponsor_1.checks.count(), 1)
        self.assertEqual(sponsor_3.checks.count(), 1)

        messages = process_single_sponsor_check(self.devcheck_7)

        # duplicate record still has the check
        self.assertEqual(sponsor_1.checks.count(), 1)
        # principal record has name number of checks still
        self.assertEqual(sponsor_3.checks.count(), 1)

        id = self.devcheck_7.id
        self.assertIn(f"[{id}]: Start - Solving check on duplicate record", messages)

        expected_message = (
            f"[{id}]: Principal sponsor with id="
            f"{sponsor_3.id} already has a check of "
            "this type, not duplicating"
        )

        self.assertEqual(expected_message, messages[-1])


class ProcessSingleAccommodationExistsCheckTest(BaseTestCase):
    def test_it_wont_process_incorrect_check_type(self):
        check = DevCheckV2Factory(
            check_type=CheckType.objects.get(id=CheckType.Id.ACCOMM_SUITABLE),
        )

        messages = process_single_accommodation_exists_check(check)

        self.assertEqual(
            f"[{check.id}]: Is not an Accommodation exists type check", messages[-1]
        )

    def test_it_wont_process_incorrect_date(self):
        check = DevCheckV2Factory(
            check_type=CheckType.objects.get(id=CheckType.Id.ACCOMM_EXISTS),
            create_at=None,
        )

        messages = process_single_accommodation_exists_check(check)

        self.assertEqual(f"[{check.id}]: Missing create_at date", messages[-1])

    def test_it_wont_process_pre_live_checks(self):
        check = DevCheckV2Factory(
            check_type=CheckType.objects.get(id=CheckType.Id.ACCOMM_EXISTS),
            create_at=parse_datetime("2025-09-14T23:59:59Z"),
        )

        messages = process_single_accommodation_exists_check(check)

        self.assertEqual(
            f"[{check.id}]: Created before share 'Go Live' date", messages[-1]
        )

    def test_it_wont_process_if_missing_linked_dup_record(self):
        accommodation = MvAccommodationFactory(is_principal=True)
        check = DevCheckV2Factory(
            check_type=CheckType.objects.get(id=CheckType.Id.ACCOMM_EXISTS),
            create_at=parse_datetime("2025-10-15T12:00:00Z"),
        )
        check.accommodation.add(accommodation)

        messages = process_single_accommodation_exists_check(check)

        expected_message = (
            f"[{check.id}]: Is not linked to duplicate accommodation record"
        )

        self.assertEqual(expected_message, messages[-1])

    def test_it_wont_process_check_without_master_record(self):
        accommodation = MvAccommodationFactory(full_address="", is_principal=False)
        check = DevCheckV2Factory(
            check_type=CheckType.objects.get(id=CheckType.Id.ACCOMM_EXISTS),
            create_at=parse_datetime("2025-10-15T12:00:00Z"),
        )
        check.accommodation.add(accommodation)

        messages = process_single_accommodation_exists_check(check)

        expected_message = (
            f"[{check.id}]:Accommodation with id={accommodation.id} marked "
            "with is_principal=False but is missing a AccommodationMasterRecord"
        )

        self.assertEqual(expected_message, messages[-1])

    def test_it_wont_process_check_with_broken_master_records(self):
        accommodation_1 = MvAccommodationFactory(full_address="", is_principal=False)
        accommodation_2 = MvAccommodationFactory(full_address="", is_principal=False)

        check = DevCheckV2Factory(
            check_type=CheckType.objects.get(id=CheckType.Id.ACCOMM_EXISTS),
            create_at=parse_datetime("2025-10-15T12:00:00Z"),
        )
        check.accommodation.add(accommodation_1)

        master_record = AccommodationMasterRecordFactory(principal_record_id=None)
        master_record.accommodations.set([accommodation_1, accommodation_2])

        messages = process_single_accommodation_exists_check(check)

        expected_message = (
            f"[{check.id}]: AccommodationMasterRecord with id="
            f"{master_record.record_id} has no principal accommodation"
        )

        self.assertEqual(expected_message, messages[-1])

    def test_it_wont_process_if_check_already_exists(self):
        accommodation_1 = MvAccommodationFactory(full_address="", is_principal=False)
        accommodation_2 = MvAccommodationFactory(full_address="", is_principal=False)
        accommodation_3 = MvAccommodationFactory(full_address="", is_principal=True)
        master_record = AccommodationMasterRecordFactory(
            principal_record_id=accommodation_3.id
        )
        master_record.accommodations.set([accommodation_1, accommodation_2])

        check = DevCheckV2Factory(
            check_type=CheckType.objects.get(id=CheckType.Id.ACCOMM_EXISTS),
            create_at=parse_datetime("2025-10-15T12:00:00Z"),
        )
        check.accommodation.add(accommodation_1)

        check_2 = DevCheckV2Factory(
            check_type=CheckType.objects.get(id=CheckType.Id.ACCOMM_EXISTS),
            create_at=parse_datetime("2025-10-15T12:00:00Z"),
        )
        check_2.accommodation.add(accommodation_3)

        master_record = AccommodationMasterRecordFactory()
        master_record.accommodations.set(
            [accommodation_1, accommodation_2, accommodation_3]
        )

        self.assertEqual(accommodation_1.checks.count(), 1)
        self.assertEqual(accommodation_3.checks.count(), 1)

        messages = process_single_accommodation_exists_check(check)

        # duplicate record still has the check
        self.assertEqual(accommodation_1.checks.count(), 1)
        # principal record has now a check too
        self.assertEqual(accommodation_3.checks.count(), 1)

        expected_message = (
            f"[{check.id}]: Principal accommodation with id="
            f"{accommodation_3.id} already has a check of "
            "this type, not duplicating"
        )

        self.assertEqual(expected_message, messages[-1])

    def test_it_duplicates_passed_check(self):
        accommodation_1 = MvAccommodationFactory(full_address="", is_principal=False)
        accommodation_2 = MvAccommodationFactory(full_address="", is_principal=False)
        accommodation_3 = MvAccommodationFactory(full_address="", is_principal=True)
        master_record = AccommodationMasterRecordFactory(
            principal_record_id=accommodation_3.id
        )
        master_record.accommodations.set([accommodation_1, accommodation_2])

        passed_check = DevCheckV2Factory(
            check_type=CheckType.objects.get(id=CheckType.Id.ACCOMM_EXISTS),
            check_status=DevCheckV2.CheckStatus.PASSED,
            create_at=parse_datetime("2025-10-01T12:00:00Z"),
        )
        passed_check.accommodation.add(accommodation_1)

        self.assertEqual(accommodation_1.checks.count(), 1)
        self.assertEqual(accommodation_3.checks.count(), 0)

        messages = process_single_accommodation_exists_check(passed_check)

        # duplicate record still has the check
        self.assertEqual(accommodation_1.checks.count(), 1)
        # principal record has now a check too
        self.assertEqual(accommodation_3.checks.count(), 1)

        id = passed_check.id
        self.assertEqual(
            f"[{id}]: Start - Solving check on duplicate record", messages[0]
        )
        self.assertEqual(
            f"[{id}]: End - Solving check on duplicate record", messages[-1]
        )

    def test_it_wont_duplicates_failed_check(self):
        accommodation_1 = MvAccommodationFactory(full_address="", is_principal=False)
        accommodation_2 = MvAccommodationFactory(full_address="", is_principal=False)
        accommodation_3 = MvAccommodationFactory(full_address="", is_principal=True)
        master_record = AccommodationMasterRecordFactory(
            principal_record_id=accommodation_3.id
        )
        master_record.accommodations.set([accommodation_1, accommodation_2])

        check = DevCheckV2Factory(
            check_type=CheckType.objects.get(id=CheckType.Id.ACCOMM_EXISTS),
            check_status=DevCheckV2.CheckStatus.FAILED,
            create_at=parse_datetime("2025-10-01T12:00:00Z"),
        )
        check.accommodation.add(accommodation_1)

        self.assertEqual(accommodation_1.checks.count(), 1)
        self.assertEqual(accommodation_3.checks.count(), 0)
        self.assertEqual(SafeguardingReferral.objects.count(), 0)

        messages = process_single_accommodation_exists_check(check)

        # duplicate record still has the check
        self.assertEqual(accommodation_1.checks.count(), 1)
        # principal record has now a check too
        self.assertEqual(accommodation_3.checks.count(), 1)
        # Escalation not created
        self.assertEqual(SafeguardingReferral.objects.count(), 0)

        new_check = accommodation_3.checks.first()
        expected_message = (
            f"[{check.id}]: Escalation not raised for new failed "
            f"check with id={new_check.id} linked against principal"
            f" accommodation with id={accommodation_3.id}. "
            "Principal accommodation not attached to any ARs"
        )

        self.assertEqual(expected_message, messages[-1])

    def test_it_duplicates_failed_check(self):
        accommodation_1 = MvAccommodationFactory(full_address="", is_principal=False)
        accommodation_2 = MvAccommodationFactory(full_address="", is_principal=False)
        accommodation_3 = MvAccommodationFactory(full_address="", is_principal=True)
        master_record = AccommodationMasterRecordFactory(
            principal_record_id=accommodation_3.id
        )
        master_record.accommodations.set([accommodation_1, accommodation_2])

        check = DevCheckV2Factory(
            check_type=CheckType.objects.get(id=CheckType.Id.ACCOMM_EXISTS),
            check_status=DevCheckV2.CheckStatus.FAILED,
            create_at=parse_datetime("2025-10-01T12:00:00Z"),
        )
        check.accommodation.add(accommodation_1)

        person = MvPersonFactory(id="person_1", accommodation_request=None)
        MvAccommodationRequestFactory(
            primary_accommodation=accommodation_3,
            person_id=[person.id],
        )

        self.assertEqual(accommodation_1.checks.count(), 1)
        self.assertEqual(accommodation_3.checks.count(), 0)
        self.assertEqual(SafeguardingReferral.objects.count(), 0)

        messages = process_single_accommodation_exists_check(check)

        # duplicate record still has the check
        self.assertEqual(accommodation_1.checks.count(), 1)
        # principal record has now a check too
        self.assertEqual(accommodation_3.checks.count(), 1)
        # Escalation created
        self.assertEqual(SafeguardingReferral.objects.count(), 1)
        # Escalated check is against the right person
        escalated_check = SafeguardingReferral.objects.first()
        self.assertEqual(escalated_check.person.id, person.id)

        id = check.id
        self.assertEqual(
            f"[{id}]: Start - Solving check on duplicate record", messages[0]
        )
        self.assertEqual(
            f"[{id}]: End - Solving check on duplicate record", messages[-1]
        )


class ProcessSingleAccommodationSuitableCheckTest(BaseTestCase):
    def test_it_wont_process_incorrect_check_type(self):
        check = DevCheckV2Factory(
            check_type=CheckType.objects.get(id=CheckType.Id.ACCOMM_EXISTS),
        )

        messages = process_single_accommodation_suitable_check(check)

        self.assertEqual(
            f"[{check.id}]: Is not an Accommodation suitable type check", messages[-1]
        )

    def test_it_wont_process_incorrect_date(self):
        check = DevCheckV2Factory(
            check_type=CheckType.objects.get(id=CheckType.Id.ACCOMM_SUITABLE),
            create_at=None,
        )

        messages = process_single_accommodation_suitable_check(check)

        self.assertEqual(f"[{check.id}]: Missing create_at date", messages[-1])

    def test_it_wont_process_pre_live_checks(self):
        check = DevCheckV2Factory(
            check_type=CheckType.objects.get(id=CheckType.Id.ACCOMM_SUITABLE),
            create_at=parse_datetime("2025-09-14T23:59:59Z"),
        )

        messages = process_single_accommodation_suitable_check(check)

        self.assertEqual(
            f"[{check.id}]: Created before share 'Go Live' date", messages[-1]
        )

    def test_it_wont_process_if_missing_linked_dup_record(self):
        accommodation = MvAccommodationFactory(is_principal=True)
        check = DevCheckV2Factory(
            check_type=CheckType.objects.get(id=CheckType.Id.ACCOMM_SUITABLE),
            create_at=parse_datetime("2025-10-15T12:00:00Z"),
        )
        check.accommodation.add(accommodation)

        messages = process_single_accommodation_suitable_check(check)

        expected_message = (
            f"[{check.id}]: Is not linked to duplicate accommodation record"
        )

        self.assertEqual(expected_message, messages[-1])

    def test_it_wont_process_check_without_master_record(self):
        accommodation = MvAccommodationFactory(full_address="", is_principal=False)
        check = DevCheckV2Factory(
            check_type=CheckType.objects.get(id=CheckType.Id.ACCOMM_SUITABLE),
            create_at=parse_datetime("2025-10-15T12:00:00Z"),
        )
        check.accommodation.add(accommodation)

        messages = process_single_accommodation_suitable_check(check)

        expected_message = (
            f"[{check.id}]:Accommodation with id={accommodation.id} marked "
            "with is_principal=False but is missing a AccommodationMasterRecord"
        )

        self.assertEqual(expected_message, messages[-1])

    def test_it_wont_process_check_with_broken_master_records(self):
        accommodation_1 = MvAccommodationFactory(full_address="", is_principal=False)
        accommodation_2 = MvAccommodationFactory(full_address="", is_principal=False)
        check = DevCheckV2Factory(
            check_type=CheckType.objects.get(id=CheckType.Id.ACCOMM_SUITABLE),
            create_at=parse_datetime("2025-10-15T12:00:00Z"),
        )
        check.accommodation.add(accommodation_1)

        master_record = AccommodationMasterRecordFactory(principal_record_id=None)
        master_record.accommodations.set([accommodation_1, accommodation_2])

        messages = process_single_accommodation_suitable_check(check)

        expected_message = (
            f"[{check.id}]: AccommodationMasterRecord with id="
            f"{master_record.record_id} has no principal accommodation"
        )

        self.assertEqual(expected_message, messages[-1])

    def test_it_wont_process_check_with_missing_ar_link(self):
        accommodation_1 = MvAccommodationFactory(full_address="", is_principal=False)
        accommodation_2 = MvAccommodationFactory(full_address="", is_principal=False)
        accommodation_3 = MvAccommodationFactory(full_address="", is_principal=True)
        check = DevCheckV2Factory(
            check_type=CheckType.objects.get(id=CheckType.Id.ACCOMM_SUITABLE),
            create_at=parse_datetime("2025-10-15T12:00:00Z"),
        )
        check.accommodation.add(accommodation_1)

        master_record = AccommodationMasterRecordFactory(
            principal_record_id=accommodation_3.id
        )
        master_record.accommodations.set([accommodation_1, accommodation_2])

        messages = process_single_accommodation_suitable_check(check)

        expected_message = (
            f"[{check.id}]: Escalation not raised. Check with id={check.id} "
            "is not attached to any ARs"
        )

        self.assertEqual(expected_message, messages[-1])

    def test_it_wont_duplicate_check_if_principal_already_has_it(self):
        accommodation_1 = MvAccommodationFactory(full_address="", is_principal=False)
        accommodation_2 = MvAccommodationFactory(full_address="", is_principal=False)
        accommodation_3 = MvAccommodationFactory(full_address="", is_principal=True)

        person = MvPersonFactory(accommodation_request=None)
        accommodation_request = MvAccommodationRequestFactory(person_id=[person.id])

        check = DevCheckV2Factory(
            check_type=CheckType.objects.get(id=CheckType.Id.ACCOMM_SUITABLE),
            create_at=parse_datetime("2025-10-15T12:00:00Z"),
            check_status=DevCheckV2.CheckStatus.PASSED,
        )
        check.accommodation.add(accommodation_1)
        check.AR.add(accommodation_request)

        check_2 = DevCheckV2Factory(
            check_type=CheckType.objects.get(id=CheckType.Id.ACCOMM_SUITABLE),
            create_at=parse_datetime("2025-10-15T12:00:00Z"),
            check_status=DevCheckV2.CheckStatus.PASSED,
        )
        check_2.accommodation.add(accommodation_3)
        check_2.AR.add(accommodation_request)

        master_record = AccommodationMasterRecordFactory(
            principal_record_id=accommodation_3.id
        )
        master_record.accommodations.set([accommodation_1, accommodation_2])

        self.assertEqual(accommodation_1.checks.count(), 1)
        self.assertEqual(accommodation_3.checks.count(), 1)

        messages = process_single_accommodation_suitable_check(check)

        # duplicate record still has the check
        self.assertEqual(accommodation_1.checks.count(), 1)
        # principal record still has one check
        self.assertEqual(accommodation_3.checks.count(), 1)

        self.assertEqual(
            (
                f"[{check.id}]: Principal accommodation with id="
                f"{accommodation_3.id} already has a check of "
                "this type, not duplicating"
            ),
            messages[-1],
        )

    def test_it_will_duplicate_passing_check(self):
        accommodation_1 = MvAccommodationFactory(full_address="", is_principal=False)
        accommodation_2 = MvAccommodationFactory(full_address="", is_principal=False)
        accommodation_3 = MvAccommodationFactory(full_address="", is_principal=True)

        person = MvPersonFactory(accommodation_request=None)
        accommodation_request = MvAccommodationRequestFactory(person_id=[person.id])

        check = DevCheckV2Factory(
            check_type=CheckType.objects.get(id=CheckType.Id.ACCOMM_SUITABLE),
            create_at=parse_datetime("2025-10-15T12:00:00Z"),
            check_status=DevCheckV2.CheckStatus.PASSED,
        )
        check.accommodation.add(accommodation_1)
        check.AR.add(accommodation_request)

        master_record = AccommodationMasterRecordFactory(
            principal_record_id=accommodation_3.id
        )
        master_record.accommodations.set([accommodation_1, accommodation_2])

        self.assertEqual(accommodation_1.checks.count(), 1)
        self.assertEqual(accommodation_3.checks.count(), 0)

        messages = process_single_accommodation_suitable_check(check)

        # duplicate record still has the check
        self.assertEqual(accommodation_1.checks.count(), 1)
        # principal record has now a check too
        self.assertEqual(accommodation_3.checks.count(), 1)

        id = check.id
        self.assertEqual(
            f"[{id}]: Start - Solving check on duplicate record", messages[0]
        )
        self.assertEqual(
            f"[{id}]: End - Solving check on duplicate record", messages[-1]
        )

    def test_it_duplicates_failed_check(self):
        accommodation_1 = MvAccommodationFactory(full_address="", is_principal=False)
        accommodation_2 = MvAccommodationFactory(full_address="", is_principal=False)
        accommodation_3 = MvAccommodationFactory(full_address="", is_principal=True)
        master_record = AccommodationMasterRecordFactory(
            principal_record_id=accommodation_3.id
        )
        master_record.accommodations.set([accommodation_1, accommodation_2])

        person = MvPersonFactory(accommodation_request=None)
        accommodation_request = MvAccommodationRequestFactory(person_id=[person.id])

        check = DevCheckV2Factory(
            check_type=CheckType.objects.get(id=CheckType.Id.ACCOMM_SUITABLE),
            check_status=DevCheckV2.CheckStatus.FAILED,
            create_at=parse_datetime("2025-10-01T12:00:00Z"),
        )
        check.accommodation.add(accommodation_1)
        check.AR.add(accommodation_request)

        self.assertEqual(accommodation_1.checks.count(), 1)
        self.assertEqual(accommodation_3.checks.count(), 0)
        self.assertEqual(SafeguardingReferral.objects.count(), 0)

        messages = process_single_accommodation_suitable_check(check)

        # duplicate record still has the check
        self.assertEqual(accommodation_1.checks.count(), 1)
        # principal record has now a check too
        self.assertEqual(accommodation_3.checks.count(), 1)
        # Escalation created
        self.assertEqual(SafeguardingReferral.objects.count(), 1)
        # Escalated check is against the right person
        escalated_check = SafeguardingReferral.objects.first()
        self.assertEqual(escalated_check.person.id, person.id)

        id = check.id
        self.assertEqual(
            f"[{id}]: Start - Solving check on duplicate record", messages[0]
        )
        self.assertEqual(
            f"[{id}]: End - Solving check on duplicate record", messages[-1]
        )


class ProcessUpdateGuestTitlesTest(BaseTestCase):
    def test_does_not_alter_already_correct_title(self):
        guest = MvPerson.objects.create(
            first_name="Guest", last_name="One", title="Guest One"
        )

        result = process_update_guest_titles(guest)

        guest.refresh_from_db()
        self.assertEqual(guest.title, "Guest One")
        self.assertFalse(result)

    def test_updates_incorrect_title(self):
        guest = MvPerson.objects.create(
            first_name="Guest", last_name="One", title="Guest Two"
        )

        result = process_update_guest_titles(guest)

        guest.refresh_from_db()
        self.assertEqual(guest.title, "Guest One")
        self.assertTrue(result)

    def test_handles_empty_name_values(self):
        guest = MvPerson.objects.create(first_name="Guest", title="Guest Two")

        result = process_update_guest_titles(guest)

        guest.refresh_from_db()
        self.assertEqual(guest.title, "Guest")
        self.assertTrue(result)


class FixNullArrayForLasTest(BaseTestCase):
    def _run_action(self, queryset):
        modeladmin = mock.Mock()
        request = mock.Mock(user=mock.Mock(pk=42))
        fix_null_array_for_las(modeladmin, request, queryset)
        return modeladmin

    def test_it_replaces_null_array_ltla_name_with_empty_array(self):
        ar = MvAccommodationRequestFactory(ltla_name=[None], utla_name=["Cardiff"])

        self._run_action(MvAccommodationRequest.objects.filter(id=ar.id))

        ar.refresh_from_db()
        self.assertEqual(ar.ltla_name, [])
        self.assertEqual(ar.utla_name, ["Cardiff"])

    def test_it_replaces_null_array_utla_name_with_empty_array(self):
        ar = MvAccommodationRequestFactory(ltla_name=["Cardiff"], utla_name=[None])

        self._run_action(MvAccommodationRequest.objects.filter(id=ar.id))

        ar.refresh_from_db()
        self.assertEqual(ar.ltla_name, ["Cardiff"])
        self.assertEqual(ar.utla_name, [])

    def test_it_replaces_both_null_arrays(self):
        ar = MvAccommodationRequestFactory(ltla_name=[None], utla_name=[None])

        self._run_action(MvAccommodationRequest.objects.filter(id=ar.id))

        ar.refresh_from_db()
        self.assertEqual(ar.ltla_name, [])
        self.assertEqual(ar.utla_name, [])

    def test_it_does_not_change_already_healthy_records(self):
        ar = MvAccommodationRequestFactory(ltla_name=["Cardiff"], utla_name=[])

        modeladmin = self._run_action(MvAccommodationRequest.objects.filter(id=ar.id))

        ar.refresh_from_db()
        self.assertEqual(ar.ltla_name, ["Cardiff"])
        self.assertEqual(ar.utla_name, [])
        message = modeladmin.message_user.call_args[0][1]
        self.assertIn("Fixed 0 record", message)
        self.assertIn("Skipped 1 record", message)

    def test_it_reports_fixed_and_skipped_counts(self):
        fixed_ar = MvAccommodationRequestFactory(ltla_name=[None], utla_name=[])
        skipped_ar = MvAccommodationRequestFactory(
            ltla_name=["Cardiff"], utla_name=["Cardiff"]
        )

        modeladmin = self._run_action(
            MvAccommodationRequest.objects.filter(id__in=[fixed_ar.id, skipped_ar.id])
        )

        message = modeladmin.message_user.call_args[0][1]
        self.assertIn("Fixed 1 record", message)
        self.assertIn("Skipped 1 record", message)

    def test_it_logs_the_user_and_records_fixed(self):
        ar = MvAccommodationRequestFactory(ltla_name=[None], utla_name=["Cardiff"])

        with self.assertLogs("ontology.admin_actions", level="INFO") as logs:
            self._run_action(MvAccommodationRequest.objects.filter(id=ar.id))

        self.assertIn(
            "User ID 42 ran fix_null_array_for_las and fixed 1 record(s): "
            f"[{{'id': '{ar.id}', 'fields': ['ltla_name']}}]",
            logs.output[0],
        )

    def test_it_does_not_log_untouched_records_as_fixed(self):
        ar = MvAccommodationRequestFactory(ltla_name=["Cardiff"], utla_name=[])

        with self.assertLogs("ontology.admin_actions", level="INFO") as logs:
            self._run_action(MvAccommodationRequest.objects.filter(id=ar.id))

        self.assertIn(
            "User ID 42 ran fix_null_array_for_las and fixed 0 record(s): []",
            logs.output[0],
        )


class RebuildAccommodationRequestTitleTest(BaseTestCase):
    """The action delegates to
    MvAccommodationRequest.update_stale_attributes_and_rebuild_title (mocked here);
    these tests cover the messaging and logging it builds around the results."""

    def _run_action(self, queryset):
        modeladmin = mock.Mock()
        request = mock.Mock(user=mock.Mock(pk=42))
        rebuild_accommodation_request_title(modeladmin, request, queryset)
        return modeladmin, request

    def _queryset_for(self, *ars):
        return MvAccommodationRequest.objects.filter(id__in=[ar.id for ar in ars])

    # --- messages ---------------------------------------------------------

    def test_message_reports_all_changed(self):
        ar1 = MvAccommodationRequestFactory()
        ar2 = MvAccommodationRequestFactory()

        with mock.patch.object(
            MvAccommodationRequest,
            "update_stale_attributes_and_rebuild_title",
            autospec=True,
            return_value=True,
        ):
            modeladmin, _ = self._run_action(self._queryset_for(ar1, ar2))

        message = modeladmin.message_user.call_args[0][1]
        self.assertEqual(
            "Fixed 2 records. Skipped 0 records without title change.", message
        )

    def test_message_reports_all_unchanged(self):
        ar1 = MvAccommodationRequestFactory()
        ar2 = MvAccommodationRequestFactory()

        with mock.patch.object(
            MvAccommodationRequest,
            "update_stale_attributes_and_rebuild_title",
            autospec=True,
            return_value=False,
        ):
            modeladmin, _ = self._run_action(self._queryset_for(ar1, ar2))

        message = modeladmin.message_user.call_args[0][1]
        self.assertEqual(
            "Fixed 0 records. Skipped 2 records without title change.", message
        )

    def test_message_reports_mixed_changed_and_unchanged(self):
        changed_1 = MvAccommodationRequestFactory()
        changed_2 = MvAccommodationRequestFactory()
        unchanged = MvAccommodationRequestFactory()
        changed_ids = {changed_1.id, changed_2.id}

        with mock.patch.object(
            MvAccommodationRequest,
            "update_stale_attributes_and_rebuild_title",
            autospec=True,
            side_effect=lambda ar, user: ar.id in changed_ids,
        ):
            modeladmin, _ = self._run_action(
                self._queryset_for(changed_1, changed_2, unchanged)
            )

        message = modeladmin.message_user.call_args[0][1]
        self.assertEqual(
            "Fixed 2 records. Skipped 1 record without title change.", message
        )

    def test_message_uses_singular_wording_for_single_records(self):
        changed = MvAccommodationRequestFactory()
        unchanged = MvAccommodationRequestFactory()

        with mock.patch.object(
            MvAccommodationRequest,
            "update_stale_attributes_and_rebuild_title",
            autospec=True,
            side_effect=lambda ar, user: ar.id == changed.id,
        ):
            modeladmin, _ = self._run_action(self._queryset_for(changed, unchanged))

        message = modeladmin.message_user.call_args[0][1]
        self.assertEqual(
            "Fixed 1 record. Skipped 1 record without title change.", message
        )

    def test_message_reports_a_single_failure(self):
        ar = MvAccommodationRequestFactory()

        with mock.patch.object(
            MvAccommodationRequest,
            "update_stale_attributes_and_rebuild_title",
            autospec=True,
            side_effect=DatabaseError("boom"),
        ):
            modeladmin, _ = self._run_action(self._queryset_for(ar))

        message = modeladmin.message_user.call_args[0][1]
        self.assertEqual(
            "Fixed 0 records. Skipped 0 records without title change. "
            f"Failed to update 1 record, id: {ar.id}",
            message,
        )

    def test_message_pluralises_multiple_failures(self):
        ar1 = MvAccommodationRequestFactory()
        ar2 = MvAccommodationRequestFactory()

        with mock.patch.object(
            MvAccommodationRequest,
            "update_stale_attributes_and_rebuild_title",
            autospec=True,
            side_effect=DatabaseError("boom"),
        ):
            modeladmin, _ = self._run_action(self._queryset_for(ar1, ar2))

        message = modeladmin.message_user.call_args[0][1]
        self.assertIn("Failed to update 2 records, ids: ", message)
        self.assertIn(str(ar1.id), message)
        self.assertIn(str(ar2.id), message)

    def test_empty_queryset_reports_zero_counts(self):
        with mock.patch.object(
            MvAccommodationRequest,
            "update_stale_attributes_and_rebuild_title",
            autospec=True,
        ) as mock_rebuild:
            modeladmin, _ = self._run_action(MvAccommodationRequest.objects.none())

        mock_rebuild.assert_not_called()
        message = modeladmin.message_user.call_args[0][1]
        self.assertEqual(
            "Fixed 0 records. Skipped 0 records without title change.", message
        )

    # --- logging ----------------------------------------------------------

    def test_logs_info_with_user_and_changed_ids(self):
        ar = MvAccommodationRequestFactory()

        with mock.patch.object(
            MvAccommodationRequest,
            "update_stale_attributes_and_rebuild_title",
            autospec=True,
            return_value=True,
        ):
            with self.assertLogs("ontology.admin_actions", level="INFO") as logs:
                self._run_action(self._queryset_for(ar))

        self.assertIn(
            "User ID 42 ran rebuild_accommodation_request_title "
            f"and updated 1 record(s): ['{ar.id}']",
            logs.output[0],
        )

    def test_logs_zero_changed_when_nothing_modified(self):
        ar = MvAccommodationRequestFactory()

        with mock.patch.object(
            MvAccommodationRequest,
            "update_stale_attributes_and_rebuild_title",
            autospec=True,
            return_value=False,
        ):
            with self.assertLogs("ontology.admin_actions", level="INFO") as logs:
                self._run_action(self._queryset_for(ar))

        self.assertIn(
            "User ID 42 ran rebuild_accommodation_request_title "
            "and updated 0 record(s): []",
            logs.output[0],
        )

    def test_logs_error_for_failed_records(self):
        ar = MvAccommodationRequestFactory()

        with mock.patch.object(
            MvAccommodationRequest,
            "update_stale_attributes_and_rebuild_title",
            autospec=True,
            side_effect=DatabaseError("boom"),
        ):
            with self.assertLogs("ontology.admin_actions", level="INFO") as logs:
                self._run_action(self._queryset_for(ar))

        output = "\n".join(logs.output)
        # The per-record exception is logged...
        self.assertIn(
            f"Exception in rebuild_accommodation_request_title for AR id {ar.id}",
            output,
        )
        # ...as is the summary error line...
        self.assertIn(
            "User ID 42 ran rebuild_accommodation_request_title "
            f"and failed to update 1 record(s): ['{ar.id}']",
            output,
        )
        # ...and the INFO summary is still emitted alongside it.
        self.assertIn(
            "User ID 42 ran rebuild_accommodation_request_title "
            "and updated 0 record(s): []",
            output,
        )

    # --- behaviour --------------------------------------------------------

    def test_method_is_called_with_the_user_not_the_request(
        self,
    ):
        ar = MvAccommodationRequestFactory()

        with mock.patch.object(
            MvAccommodationRequest,
            "update_stale_attributes_and_rebuild_title",
            autospec=True,
            return_value=True,
        ) as mock_rebuild:
            _, request = self._run_action(self._queryset_for(ar))

        mock_rebuild.assert_called_once()
        # autospec passes the instance as the first positional arg.
        _instance, passed_author = mock_rebuild.call_args[0]
        self.assertIs(request.user, passed_author)
