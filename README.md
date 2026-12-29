# pysifau

Typed Python data objects for the
[SIF Implementation Specification (Australia) 3.6.4](https://files.a4l.org/Implementation/AU/3.6.4/).

It reads, writes and validates SIF as XML and PESC JSON. Requires Python 3.11 or later, and
has no dependencies.

All 80 data objects of SIF AU 3.6.4 are available:

- **Student Baseline Profile:** `StudentPersonal`, `StudentSchoolEnrollment`,
  `StudentContactPersonal`, `StudentContactRelationship`, `SchoolInfo`, `LEAInfo`,
  `StaffPersonal`, `StaffAssignment`, `Identity`, `PersonPicture`,
  `PersonPrivacyObligationDocument`
- **Attendance:** `CalendarSummary`, `CalendarDate`, `SessionInfo`, `StudentDailyAttendance`,
  `StudentPeriodAttendance`, `StudentAttendanceSummary`, `StudentAttendanceTimeList`
- **Activity:** `Activity`, `SchoolPrograms`, `StudentActivityInfo`,
  `StudentActivityParticipation`, `StudentParticipation`
- **Aggregated statistics:** `AggregateCharacteristicInfo`, `AggregateStatisticFact`,
  `AggregateStatisticInfo`
- **Australian Government collections:** `AddressCollection`, `CensusCollection`,
  `CollectionAcquittal`, `CollectionDeclaration`, `CollectionRound`, `CollectionStatus`,
  `FinancialQuestionnaireCollection`, `StudentAttendanceCollection`
- **Classroom assessment:** `GradingAssignment`, `GradingAssignmentScore`, `MarkValueInfo`,
  `StudentGrade`, `StudentScoreJudgementAgainstStandard`, `TermInfo`
- **Finance:** `ChargedLocationInfo`, `Debtor`, `FinancialAccount`, `Invoice`, `Journal`,
  `PaymentReceipt`, `PurchaseOrder`, `VendorInfo`
- **Learning standards:** `LearningResource`, `LearningResourcePackage`,
  `LearningStandardDocument`, `LearningStandardItem`
- **NAPLAN:** `NAPCodeFrame`, `NAPEventStudentLink`, `NAPStudentResponseSet`, `NAPTest`,
  `NAPTestItem`, `NAPTestScoreSummary`, `NAPTestlet`
- **Timetabling and resources:** `EquipmentInfo`, `LibraryPatronStatus`, `ResourceBooking`,
  `RoomInfo`, `ScheduledActivity`, `SchoolCourseInfo`, `SectionInfo`,
  `StudentSectionEnrollment`, `TeachingGroup`, `TimeTable`, `TimeTableCell`,
  `TimeTableContainer`, `TimeTableSubject`
- **Wellbeing:** `PersonalisedPlan`, `StudentDataTransferNote`, `WellbeingAlert`,
  `WellbeingAppeal`, `WellbeingCharacteristic`, `WellbeingEvent`, `WellbeingPersonLink`,
  `WellbeingResponse`

```python
import pysifau
from pysifau.models import StudentPersonal

student = pysifau.from_xml(data, StudentPersonal)
for issue in pysifau.validate(student):
    print(issue)  # StudentPersonal/LocalId: required
payload = pysifau.to_json(student)
```

### The schema of an object

As Python objects, one field at a time:

```python
for field in pysifau.describe(model=StudentPersonal):
    print(field.name, field.type, field.required, field.privacy)
```

Or all of it, with everything inside it, as plain data that can be written as JSON:

```python
schema = pysifau.to_schema(model=StudentPersonal)
```

It has the names, types, codes with their labels, limits, privacy ratings and descriptions.
What you build from it, such as tables, is up to you.

### Reading files

Read a large collection one object at a time, without loading the whole file:

```python
with open("students.xml", "rb") as source:
    for student in pysifau.iter_xml_collection(source=source, model=StudentPersonal):
        if isinstance(student, pysifau.DecodeError):
            print(student)  # StudentPersonals/StudentPersonal[3]/ESLDateAssessed: not a valid DATE
```

Find the bytes of each record, to keep it exactly as it was sent:

```python
data: bytes = Path("students.xml").read_bytes()
for start, end in pysifau.iter_record_spans(source=io.BytesIO(data)):
    data[start:end]  # b"<StudentPersonal RefId=..."
```

Ask which version a file says it follows, even if this library cannot read it:

```python
with open("students.xml", "rb") as source:
    pysifau.declared_version(source=source)  # "3.6"
```

A document that cannot be read without losing information raises `pysifau.DecodeError`.
Error messages give the location of a problem and never the value.

## Development

```sh
uv sync
uv run python -m tools.generate          # regenerate; add --check to verify
uv run ruff format && uv run ruff check
uv run ty check
uv run pytest --cov
```

## Licence

Apache License 2.0. See `LICENSE`, and `NOTICE` for the parts that come from the SIF
specification.
