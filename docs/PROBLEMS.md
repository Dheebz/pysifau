# Problems in the specification

Faults found in the published SIF AU 3.6.4 files, and what this library does about them.

## `TimeTableContainer` has no official examples

**Where:** `spec/au/3.6.4/json/examples_AU.json`, entries `TimeTableContainer` and
`TimeTableContainers`.

**Problem:** The XML examples are empty text. The JSON examples hold no object: `{}` for
the single object and an empty list for the collection.

**Effect:** The object is tested only with invented data, against the official XSD and JSON
Schema.

**Test:** `Test_TimeTableContainer` in `tests/conformance/test_timetabling_and_resources.py`
fails if a later release has examples, so that they get used.

## `Activity.TechnicalRequirements` differs between XML and JSON

**Where:** `TechnicalRequirementsType` in `spec/au/3.6.4/xsd/CommonTypes.xsd`, and
`TechnicalRequirements` in `spec/au/3.6.4/json/jsonSchema_OpenAPI3.1_Create_AU.json`.

**Problem:** The XSD allows at most one `TechnicalRequirement`. The JSON Schema requires a
list of them.

**What we do:** Follow the XSD.

**Effect:**

- XML is read and written as the XSD says.
- JSON that sends a list there is refused with a `DecodeError`.
- JSON we write with this field filled in does not satisfy the official JSON Schema.

**Test:** `Test_Activity` in `tests/conformance/test_activity.py` records the conflict, and
fails if a later release resolves it.
