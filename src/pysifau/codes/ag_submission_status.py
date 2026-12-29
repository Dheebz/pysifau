# GENERATED FILE. DO NOT EDIT. Run: uv run python -m tools.generate
# Source: SIF AU 3.6.4, SHA256SUMS hash:
# f791666f84a672c7e295aebfa069c3c2f72a4c7666a8ad0861f8e0fb91446685
"""The ``AGSubmissionStatus`` code set."""

from pysifau._runtime.code import Code


class AGSubmissionStatus(Code):
    """SIF ``AGSubmissionStatus``.

    Status Codes associated with an AG Collection Submission. Source: Australian Government -
    Schools Hub
    """

    C_Not_Started = "Not Started", "When the round opens, and ready for submission"
    C_In_Progress = (
        "In Progress",
        "When the first data is entered in the response and passed first round of validation",
    )
    C_Declaration_Pending = (
        "Declaration Pending",
        "When all data is entered and all warnings have been addressed by the client",
    )
    Declared = "Declared", "When an authorised user declares via Schools HUB"
    C_In_Review = "In Review", "When a user selects the response and selects Begin Review"
    Exempt = (
        "Exempt",
        "When a user sets the questionnaire and client to Exempt during the collection",
    )
    Finalised = "Finalised", "When Finalise is selected by a CRM user during review"
    Reopened = "Reopened", "When reopen is selected by a user during a review"
    Processing = (
        "Processing",
        "When data has been submitted via Upload and yet to undergo first round of validation",
    )
    C_In_Error = (
        "In Error",
        "When an error has been triggered during upload processing, before the second round validation step",
    )
    Cancelled = "Cancelled", "When a departmental user has cancelled the submission"
