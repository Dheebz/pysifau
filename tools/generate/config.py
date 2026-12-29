"""What to generate, and from where."""

from __future__ import annotations

from pathlib import Path

ROOT: Path = Path(__file__).resolve().parents[2]
SPEC_VERSION: str = "3.6.4"
SPEC_DIR: Path = ROOT / "spec" / "au" / SPEC_VERSION
SCHEMA_FILE: str = "xsd/SIF_Message.xsd"
MANIFEST_FILE: str = "SHA256SUMS"
PACKAGE_DIR: Path = ROOT / "src" / "pysifau"

STUDENT_BASELINE_PROFILE: tuple[str, ...] = (
    "StudentPersonal",
    "StudentSchoolEnrollment",
    "StudentContactPersonal",
    "StudentContactRelationship",
    "SchoolInfo",
    "LEAInfo",
    "StaffPersonal",
    "StaffAssignment",
    "Identity",
    "PersonPicture",
    "PersonPrivacyObligationDocument",
)
ATTENDANCE: tuple[str, ...] = (
    "CalendarSummary",
    "CalendarDate",
    "SessionInfo",
    "StudentDailyAttendance",
    "StudentPeriodAttendance",
    "StudentAttendanceSummary",
    "StudentAttendanceTimeList",
)
ACTIVITY: tuple[str, ...] = (
    "Activity",
    "SchoolPrograms",
    "StudentActivityInfo",
    "StudentActivityParticipation",
    "StudentParticipation",
)
AGGREGATED_STATISTICS: tuple[str, ...] = (
    "AggregateCharacteristicInfo",
    "AggregateStatisticFact",
    "AggregateStatisticInfo",
)
AUSTRALIAN_GOVERNMENT_COLLECTIONS: tuple[str, ...] = (
    "AddressCollection",
    "CensusCollection",
    "CollectionAcquittal",
    "CollectionDeclaration",
    "CollectionRound",
    "CollectionStatus",
    "FinancialQuestionnaireCollection",
    "StudentAttendanceCollection",
)
CLASSROOM_ASSESSMENT: tuple[str, ...] = (
    "GradingAssignment",
    "GradingAssignmentScore",
    "MarkValueInfo",
    "StudentGrade",
    "StudentScoreJudgementAgainstStandard",
    "TermInfo",
)
FINANCE: tuple[str, ...] = (
    "ChargedLocationInfo",
    "Debtor",
    "FinancialAccount",
    "Invoice",
    "Journal",
    "PaymentReceipt",
    "PurchaseOrder",
    "VendorInfo",
)
LEARNING_STANDARDS: tuple[str, ...] = (
    "LearningResource",
    "LearningResourcePackage",
    "LearningStandardDocument",
    "LearningStandardItem",
)
NAPLAN: tuple[str, ...] = (
    "NAPCodeFrame",
    "NAPEventStudentLink",
    "NAPStudentResponseSet",
    "NAPTest",
    "NAPTestItem",
    "NAPTestScoreSummary",
    "NAPTestlet",
)
TIMETABLING_AND_RESOURCES: tuple[str, ...] = (
    "EquipmentInfo",
    "LibraryPatronStatus",
    "ResourceBooking",
    "RoomInfo",
    "ScheduledActivity",
    "SchoolCourseInfo",
    "SectionInfo",
    "StudentSectionEnrollment",
    "TeachingGroup",
    "TimeTable",
    "TimeTableCell",
    "TimeTableContainer",
    "TimeTableSubject",
)
WELLBEING: tuple[str, ...] = (
    "PersonalisedPlan",
    "StudentDataTransferNote",
    "WellbeingAlert",
    "WellbeingAppeal",
    "WellbeingCharacteristic",
    "WellbeingEvent",
    "WellbeingPersonLink",
    "WellbeingResponse",
)

OBJECTS: tuple[str, ...] = (
    *STUDENT_BASELINE_PROFILE,
    *ATTENDANCE,
    *ACTIVITY,
    *AGGREGATED_STATISTICS,
    *AUSTRALIAN_GOVERNMENT_COLLECTIONS,
    *CLASSROOM_ASSESSMENT,
    *FINANCE,
    *LEARNING_STANDARDS,
    *NAPLAN,
    *TIMETABLING_AND_RESOURCES,
    *WELLBEING,
)
"""The data objects to generate. Every type they use is generated too."""
