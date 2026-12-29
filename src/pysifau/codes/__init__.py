# GENERATED FILE. DO NOT EDIT. Run: uv run python -m tools.generate
# Source: SIF AU 3.6.4, SHA256SUMS hash:
# f791666f84a672c7e295aebfa069c3c2f72a4c7666a8ad0861f8e0fb91446685
"""SIF AU code sets."""

from pysifau.codes.ac_strand import ACStrand
from pysifau.codes.accompaniment import Accompaniment
from pysifau.codes.activity_evaluation_evaluation_type import ActivityEvaluationEvaluationType
from pysifau.codes.activity_involvement_code import ActivityInvolvementCode
from pysifau.codes.activity_type import ActivityType
from pysifau.codes.address_collection_student_reporting_parent2 import (
    AddressCollectionStudentReportingParent2,
)
from pysifau.codes.address_role import AddressRole
from pysifau.codes.address_type import AddressType
from pysifau.codes.ag_collection import AGCollection
from pysifau.codes.ag_context_question import AGContextQuestion
from pysifau.codes.ag_submission_status import AGSubmissionStatus
from pysifau.codes.aggregate_statistic_fact_excluded import AggregateStatisticFactExcluded
from pysifau.codes.aggregate_statistic_info_measure import AggregateStatisticInfoMeasure
from pysifau.codes.alert_message_type import AlertMessageType
from pysifau.codes.attendance_code import AttendanceCode
from pysifau.codes.attendance_info_counts_toward_attendance import (
    AttendanceInfoCountsTowardAttendance,
)
from pysifau.codes.attendance_status import AttendanceStatus
from pysifau.codes.au_code_sets0211_program_availability import AUCodeSets0211ProgramAvailability
from pysifau.codes.au_code_sets0792_identification_procedure import (
    AUCodeSets0792IdentificationProcedure,
)
from pysifau.codes.australian_citizenship_status import AustralianCitizenshipStatus
from pysifau.codes.australian_standard_classification_of_cultural_and_ethnic_groups_ascceg import (
    AustralianStandardClassificationOfCulturalAndEthnicGroupsASCCEG,
)
from pysifau.codes.australian_standard_classification_of_languages_ascl import (
    AustralianStandardClassificationOfLanguagesASCL,
)
from pysifau.codes.australian_standard_classification_of_religious_groups_ascrg import (
    AustralianStandardClassificationOfReligiousGroupsASCRG,
)
from pysifau.codes.australian_time_zone import AustralianTimeZone
from pysifau.codes.billed_entity_sif_ref_object import BilledEntitySifRefObject
from pysifau.codes.birthdate_verification import BirthdateVerification
from pysifau.codes.boarding import Boarding
from pysifau.codes.calculation_rule_type import CalculationRuleType
from pysifau.codes.calendar_event import CalendarEvent
from pysifau.codes.calendar_sif_ref_object import CalendarSifRefObject
from pysifau.codes.census_staff_cohort_gender import CensusStaffCohortGender
from pysifau.codes.census_staff_cohort_indigenous_type import CensusStaffCohortIndigenousType
from pysifau.codes.census_student_cohort_gender import CensusStudentCohortGender
from pysifau.codes.census_student_cohort_indigenous_type import CensusStudentCohortIndigenousType
from pysifau.codes.census_student_education_mode import CensusStudentEducationMode
from pysifau.codes.census_student_overseas_student import CensusStudentOverseasStudent
from pysifau.codes.census_student_student_on_visa import CensusStudentStudentOnVisa
from pysifau.codes.charged_location_info_location_type import ChargedLocationInfoLocationType
from pysifau.codes.contact_method import ContactMethod
from pysifau.codes.creation_user_type import CreationUserType
from pysifau.codes.day_value_code import DayValueCode
from pysifau.codes.debit_or_credit_amount_type import DebitOrCreditAmountType
from pysifau.codes.detention_category import DetentionCategory
from pysifau.codes.duration_units import DurationUnits
from pysifau.codes.dwelling_arrangement import DwellingArrangement
from pysifau.codes.early_childhood_provider_type import EarlyChildhoodProviderType
from pysifau.codes.education_agency_type import EducationAgencyType
from pysifau.codes.education_level import EducationLevel
from pysifau.codes.electronic_id_type import ElectronicIdType
from pysifau.codes.email_type import EmailType
from pysifau.codes.employment_type import EmploymentType
from pysifau.codes.english_proficiency import EnglishProficiency
from pysifau.codes.enrollment_time_frame import EnrollmentTimeFrame
from pysifau.codes.entry_type import EntryType
from pysifau.codes.equipment_info_sif_ref_id_sif_ref_object import EquipmentInfoSifRefIdSifRefObject
from pysifau.codes.equipment_type import EquipmentType
from pysifau.codes.event_category import EventCategory
from pysifau.codes.event_sub_category import EventSubCategory
from pysifau.codes.exclusion_rule_type import ExclusionRuleType
from pysifau.codes.exit_withdrawal_status import ExitWithdrawalStatus
from pysifau.codes.exit_withdrawal_type import ExitWithdrawalType
from pysifau.codes.federal_electorate import FederalElectorate
from pysifau.codes.ffpos_status_code import FFPOSStatusCode
from pysifau.codes.financial_account_class_type import FinancialAccountClassType
from pysifau.codes.ftpt_status_code import FTPTStatusCode
from pysifau.codes.generic_yes_no import GenericYesNo
from pysifau.codes.grade_progress_level import GradeProgressLevel
from pysifau.codes.group_category_code import GroupCategoryCode
from pysifau.codes.homeroom_sif_ref_object import HomeroomSifRefObject
from pysifau.codes.identity_authentication_source import IdentityAuthenticationSource
from pysifau.codes.identity_sif_ref_id_sif_ref_object import IdentitySifRefIdSifRefObject
from pysifau.codes.immunisation_certificate_status import ImmunisationCertificateStatus
from pysifau.codes.indigenous_status import IndigenousStatus
from pysifau.codes.invoice_ledger import InvoiceLedger
from pysifau.codes.invoiced_entity_sif_ref_object import InvoicedEntitySifRefObject
from pysifau.codes.iso4217_currency_names_and_code_elements import (
    ISO4217CurrencyNamesAndCodeElements,
)
from pysifau.codes.language_type import LanguageType
from pysifau.codes.learning_standard_document_document_status import (
    LearningStandardDocumentDocumentStatus,
)
from pysifau.codes.learning_standard_document_source import LearningStandardDocumentSource
from pysifau.codes.learning_standard_item_relationship_types import (
    LearningStandardItemRelationshipTypes,
)
from pysifau.codes.library_patron_status_patron_ref_object import LibraryPatronStatusPatronRefObject
from pysifau.codes.location_ref_id_sif_ref_object import LocationRefIdSifRefObject
from pysifau.codes.location_type import LocationType
from pysifau.codes.managing_school_sif_ref_object import ManagingSchoolSifRefObject
from pysifau.codes.marital_status_aihw import MaritalStatusAIHW
from pysifau.codes.medical_alert_message_severity import MedicalAlertMessageSeverity
from pysifau.codes.medium_of_instruction import MediumOfInstruction
from pysifau.codes.name_of_record_type import NameOfRecordType
from pysifau.codes.name_usage_type import NameUsageType
from pysifau.codes.nap_jurisdiction import NAPJurisdiction
from pysifau.codes.nap_participation_code import NAPParticipationCode
from pysifau.codes.nap_response_correctness import NAPResponseCorrectness
from pysifau.codes.nap_test_domain import NAPTestDomain
from pysifau.codes.nap_test_item_marking_type import NAPTestItemMarkingType
from pysifau.codes.nap_test_item_type import NAPTestItemType
from pysifau.codes.nap_test_type import NAPTestType
from pysifau.codes.nap_writing_genre import NAPWritingGenre
from pysifau.codes.nccd_adjustment import NCCDAdjustment
from pysifau.codes.nccd_disability import NCCDDisability
from pysifau.codes.non_school_education import NonSchoolEducation
from pysifau.codes.operational_status import OperationalStatus
from pysifau.codes.originating_transaction_ref_id_sif_ref_object import (
    OriginatingTransactionRefIdSifRefObject,
)
from pysifau.codes.other_code_codeset import OtherCodeCodeset
from pysifau.codes.other_lea_sif_ref_object import OtherLEASifRefObject
from pysifau.codes.parent_object_ref_id_sif_ref_object import ParentObjectRefIdSifRefObject
from pysifau.codes.password_algorithm import PasswordAlgorithm
from pysifau.codes.payment_receipt_transaction_type import PaymentReceiptTransactionType
from pysifau.codes.permanent_resident_status import PermanentResidentStatus
from pysifau.codes.permission_category_code import PermissionCategoryCode
from pysifau.codes.permission_to_participate_permission_value import (
    PermissionToParticipatePermissionValue,
)
from pysifau.codes.person_involvement_person_ref_id_sif_ref_object import (
    PersonInvolvementPersonRefIdSifRefObject,
)
from pysifau.codes.person_privacy_obligation_document_contact_for_requests_object_type_name import (
    PersonPrivacyObligationDocumentContactForRequestsObjectTypeName,
)
from pysifau.codes.person_privacy_obligation_document_parent_object_type_name import (
    PersonPrivacyObligationDocumentParentObjectTypeName,
)
from pysifau.codes.personalised_plan import PersonalisedPlan
from pysifau.codes.picture_source import PictureSource
from pysifau.codes.pnp_code import PNPCode
from pysifau.codes.pre_primary_hours import PrePrimaryHours
from pysifau.codes.program_funding_source_code import ProgramFundingSourceCode
from pysifau.codes.program_status_code import ProgramStatusCode
from pysifau.codes.promotion_info_promotion_status import PromotionInfoPromotionStatus
from pysifau.codes.public_school_catchment_status import PublicSchoolCatchmentStatus
from pysifau.codes.receiving_location_of_instruction import ReceivingLocationOfInstruction
from pysifau.codes.relationship_to_student import RelationshipToStudent
from pysifau.codes.resource_ref_id_sif_ref_object import ResourceRefIdSifRefObject
from pysifau.codes.resources_resource_type import ResourcesResourceType
from pysifau.codes.scheduled_activity_type import ScheduledActivityType
from pysifau.codes.school_co_ed_status import SchoolCoEdStatus
from pysifau.codes.school_course_info_override_override import SchoolCourseInfoOverrideOverride
from pysifau.codes.school_education_level_type import SchoolEducationLevelType
from pysifau.codes.school_enrollment_type import SchoolEnrollmentType
from pysifau.codes.school_focus_code import SchoolFocusCode
from pysifau.codes.school_level import SchoolLevel
from pysifau.codes.school_location import SchoolLocation
from pysifau.codes.school_sector_code import SchoolSectorCode
from pysifau.codes.school_system import SchoolSystem
from pysifau.codes.section_info_count_for_attendance import SectionInfoCountForAttendance
from pysifau.codes.section_info_summer_school import SectionInfoSummerSchool
from pysifau.codes.session_type import SessionType
from pysifau.codes.sex_code import SexCode
from pysifau.codes.sif_extended_element_sif_action import SifExtendedElementSifAction
from pysifau.codes.source_code_type import SourceCodeType
from pysifau.codes.source_object_sif_ref_object import SourceObjectSifRefObject
from pysifau.codes.staff_activity import StaffActivity
from pysifau.codes.staff_ref_id_sif_ref_object import StaffRefIdSifRefObject
from pysifau.codes.staff_status import StaffStatus
from pysifau.codes.standard_australian_classification_of_countries_sacc import (
    StandardAustralianClassificationOfCountriesSACC,
)
from pysifau.codes.state_territory_code import StateTerritoryCode
from pysifau.codes.statistical_area_spatial_unit_type import StatisticalAreaSpatialUnitType
from pysifau.codes.stats_cohort_cohort_gender import StatsCohortCohortGender
from pysifau.codes.stats_cohort_stats_indigenous_student_type import (
    StatsCohortStatsIndigenousStudentType,
)
from pysifau.codes.student_contact_relationship_parent_relationship_status import (
    StudentContactRelationshipParentRelationshipStatus,
)
from pysifau.codes.student_family_program_type import StudentFamilyProgramType
from pysifau.codes.student_most_recent_container_disability_category import (
    StudentMostRecentContainerDisabilityCategory,
)
from pysifau.codes.student_most_recent_container_disability_level_of_adjustment import (
    StudentMostRecentContainerDisabilityLevelOfAdjustment,
)
from pysifau.codes.student_school_enrollment_record_closure_reason import (
    StudentSchoolEnrollmentRecordClosureReason,
)
from pysifau.codes.suspension_category import SuspensionCategory
from pysifau.codes.systemic_status import SystemicStatus
from pysifau.codes.teacher_cover_credit import TeacherCoverCredit
from pysifau.codes.teacher_cover_supervision import TeacherCoverSupervision
from pysifau.codes.telephone_number_type import TelephoneNumberType
from pysifau.codes.time_table_change_type import TimeTableChangeType
from pysifau.codes.time_table_period_bell_period import TimeTablePeriodBellPeriod
from pysifau.codes.time_table_period_regular_school_period import TimeTablePeriodRegularSchoolPeriod
from pysifau.codes.time_table_period_use_in_attendance_calculations import (
    TimeTablePeriodUseInAttendanceCalculations,
)
from pysifau.codes.travel_mode import TravelMode
from pysifau.codes.visa_study_entitlement import VisaStudyEntitlement
from pysifau.codes.visa_sub_class import VisaSubClass
from pysifau.codes.wellbeing_alert_category import WellbeingAlertCategory
from pysifau.codes.wellbeing_appeal_status import WellbeingAppealStatus
from pysifau.codes.wellbeing_characteristic_category import WellbeingCharacteristicCategory
from pysifau.codes.wellbeing_characteristic_classification import (
    WellbeingCharacteristicClassification,
)
from pysifau.codes.wellbeing_characteristic_sub_category import WellbeingCharacteristicSubCategory
from pysifau.codes.wellbeing_event_category_class import WellbeingEventCategoryClass
from pysifau.codes.wellbeing_event_location import WellbeingEventLocation
from pysifau.codes.wellbeing_event_time_period import WellbeingEventTimePeriod
from pysifau.codes.wellbeing_person_link_person_ref_id_sif_ref_object import (
    WellbeingPersonLinkPersonRefIdSifRefObject,
)
from pysifau.codes.wellbeing_response_category import WellbeingResponseCategory
from pysifau.codes.wellbeing_status import WellbeingStatus
from pysifau.codes.year_level_code import YearLevelCode
from pysifau.codes.yes_or_no_category import YesOrNoCategory

__all__: list[str] = [
    "ACStrand",
    "AGCollection",
    "AGContextQuestion",
    "AGSubmissionStatus",
    "AUCodeSets0211ProgramAvailability",
    "AUCodeSets0792IdentificationProcedure",
    "Accompaniment",
    "ActivityEvaluationEvaluationType",
    "ActivityInvolvementCode",
    "ActivityType",
    "AddressCollectionStudentReportingParent2",
    "AddressRole",
    "AddressType",
    "AggregateStatisticFactExcluded",
    "AggregateStatisticInfoMeasure",
    "AlertMessageType",
    "AttendanceCode",
    "AttendanceInfoCountsTowardAttendance",
    "AttendanceStatus",
    "AustralianCitizenshipStatus",
    "AustralianStandardClassificationOfCulturalAndEthnicGroupsASCCEG",
    "AustralianStandardClassificationOfLanguagesASCL",
    "AustralianStandardClassificationOfReligiousGroupsASCRG",
    "AustralianTimeZone",
    "BilledEntitySifRefObject",
    "BirthdateVerification",
    "Boarding",
    "CalculationRuleType",
    "CalendarEvent",
    "CalendarSifRefObject",
    "CensusStaffCohortGender",
    "CensusStaffCohortIndigenousType",
    "CensusStudentCohortGender",
    "CensusStudentCohortIndigenousType",
    "CensusStudentEducationMode",
    "CensusStudentOverseasStudent",
    "CensusStudentStudentOnVisa",
    "ChargedLocationInfoLocationType",
    "ContactMethod",
    "CreationUserType",
    "DayValueCode",
    "DebitOrCreditAmountType",
    "DetentionCategory",
    "DurationUnits",
    "DwellingArrangement",
    "EarlyChildhoodProviderType",
    "EducationAgencyType",
    "EducationLevel",
    "ElectronicIdType",
    "EmailType",
    "EmploymentType",
    "EnglishProficiency",
    "EnrollmentTimeFrame",
    "EntryType",
    "EquipmentInfoSifRefIdSifRefObject",
    "EquipmentType",
    "EventCategory",
    "EventSubCategory",
    "ExclusionRuleType",
    "ExitWithdrawalStatus",
    "ExitWithdrawalType",
    "FFPOSStatusCode",
    "FTPTStatusCode",
    "FederalElectorate",
    "FinancialAccountClassType",
    "GenericYesNo",
    "GradeProgressLevel",
    "GroupCategoryCode",
    "HomeroomSifRefObject",
    "ISO4217CurrencyNamesAndCodeElements",
    "IdentityAuthenticationSource",
    "IdentitySifRefIdSifRefObject",
    "ImmunisationCertificateStatus",
    "IndigenousStatus",
    "InvoiceLedger",
    "InvoicedEntitySifRefObject",
    "LanguageType",
    "LearningStandardDocumentDocumentStatus",
    "LearningStandardDocumentSource",
    "LearningStandardItemRelationshipTypes",
    "LibraryPatronStatusPatronRefObject",
    "LocationRefIdSifRefObject",
    "LocationType",
    "ManagingSchoolSifRefObject",
    "MaritalStatusAIHW",
    "MedicalAlertMessageSeverity",
    "MediumOfInstruction",
    "NAPJurisdiction",
    "NAPParticipationCode",
    "NAPResponseCorrectness",
    "NAPTestDomain",
    "NAPTestItemMarkingType",
    "NAPTestItemType",
    "NAPTestType",
    "NAPWritingGenre",
    "NCCDAdjustment",
    "NCCDDisability",
    "NameOfRecordType",
    "NameUsageType",
    "NonSchoolEducation",
    "OperationalStatus",
    "OriginatingTransactionRefIdSifRefObject",
    "OtherCodeCodeset",
    "OtherLEASifRefObject",
    "PNPCode",
    "ParentObjectRefIdSifRefObject",
    "PasswordAlgorithm",
    "PaymentReceiptTransactionType",
    "PermanentResidentStatus",
    "PermissionCategoryCode",
    "PermissionToParticipatePermissionValue",
    "PersonInvolvementPersonRefIdSifRefObject",
    "PersonPrivacyObligationDocumentContactForRequestsObjectTypeName",
    "PersonPrivacyObligationDocumentParentObjectTypeName",
    "PersonalisedPlan",
    "PictureSource",
    "PrePrimaryHours",
    "ProgramFundingSourceCode",
    "ProgramStatusCode",
    "PromotionInfoPromotionStatus",
    "PublicSchoolCatchmentStatus",
    "ReceivingLocationOfInstruction",
    "RelationshipToStudent",
    "ResourceRefIdSifRefObject",
    "ResourcesResourceType",
    "ScheduledActivityType",
    "SchoolCoEdStatus",
    "SchoolCourseInfoOverrideOverride",
    "SchoolEducationLevelType",
    "SchoolEnrollmentType",
    "SchoolFocusCode",
    "SchoolLevel",
    "SchoolLocation",
    "SchoolSectorCode",
    "SchoolSystem",
    "SectionInfoCountForAttendance",
    "SectionInfoSummerSchool",
    "SessionType",
    "SexCode",
    "SifExtendedElementSifAction",
    "SourceCodeType",
    "SourceObjectSifRefObject",
    "StaffActivity",
    "StaffRefIdSifRefObject",
    "StaffStatus",
    "StandardAustralianClassificationOfCountriesSACC",
    "StateTerritoryCode",
    "StatisticalAreaSpatialUnitType",
    "StatsCohortCohortGender",
    "StatsCohortStatsIndigenousStudentType",
    "StudentContactRelationshipParentRelationshipStatus",
    "StudentFamilyProgramType",
    "StudentMostRecentContainerDisabilityCategory",
    "StudentMostRecentContainerDisabilityLevelOfAdjustment",
    "StudentSchoolEnrollmentRecordClosureReason",
    "SuspensionCategory",
    "SystemicStatus",
    "TeacherCoverCredit",
    "TeacherCoverSupervision",
    "TelephoneNumberType",
    "TimeTableChangeType",
    "TimeTablePeriodBellPeriod",
    "TimeTablePeriodRegularSchoolPeriod",
    "TimeTablePeriodUseInAttendanceCalculations",
    "TravelMode",
    "VisaStudyEntitlement",
    "VisaSubClass",
    "WellbeingAlertCategory",
    "WellbeingAppealStatus",
    "WellbeingCharacteristicCategory",
    "WellbeingCharacteristicClassification",
    "WellbeingCharacteristicSubCategory",
    "WellbeingEventCategoryClass",
    "WellbeingEventLocation",
    "WellbeingEventTimePeriod",
    "WellbeingPersonLinkPersonRefIdSifRefObject",
    "WellbeingResponseCategory",
    "WellbeingStatus",
    "YearLevelCode",
    "YesOrNoCategory",
]
