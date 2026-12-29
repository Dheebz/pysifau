# GENERATED FILE. DO NOT EDIT. Run: uv run python -m tools.generate
# Source: SIF AU 3.6.4, SHA256SUMS hash:
# f791666f84a672c7e295aebfa069c3c2f72a4c7666a8ad0861f8e0fb91446685
"""SIF AU types: common."""

from __future__ import annotations

import datetime as dt
from dataclasses import dataclass
from decimal import Decimal

from pysifau import codes
from pysifau._runtime.fields import FieldSpec, Kind, Privacy, sif_field
from pysifau._runtime.model import SifModel
from pysifau._runtime.scalars import Scalar


@dataclass(slots=True, kw_only=True, repr=False)
class AlertMessage(SifModel):
    """SIF ``AlertMessage``.

    This is an alert message that is associated with the student.

    Attributes:
        type: This attribute specifies what type of alert message this is.
        value: The text of the element.
    """

    type: codes.AlertMessageType | str | None = sif_field(
        spec=FieldSpec(
            wire="Type",
            scalar=Scalar.TOKEN,
            code=codes.AlertMessageType,
            kind=Kind.ATTRIBUTE,
            required=True,
        )
    )
    value: str | None = sif_field(
        spec=FieldSpec(wire="", scalar=Scalar.STRING, kind=Kind.TEXT, required=True)
    )


@dataclass(slots=True, kw_only=True, repr=False)
class MedicalAlertMessage(SifModel):
    """SIF ``MedicalAlertMessage``.

    Medical alert associated with the student.

    Attributes:
        severity: The level of severity of this medical alert.
        value: The text of the element.
    """

    severity: codes.MedicalAlertMessageSeverity | str | None = sif_field(
        spec=FieldSpec(
            wire="Severity",
            scalar=Scalar.TOKEN,
            code=codes.MedicalAlertMessageSeverity,
            kind=Kind.ATTRIBUTE,
            required=True,
        )
    )
    value: str | None = sif_field(
        spec=FieldSpec(wire="", scalar=Scalar.STRING, kind=Kind.TEXT, required=True)
    )


@dataclass(slots=True, kw_only=True, repr=False)
class ElectronicId(SifModel):
    """SIF ``ElectronicId``.

    Common element used to specify entity identifiers that are read by electronic equipment.

    Attributes:
        type: Electronic ID type.
        value: The text of the element.
    """

    type: codes.ElectronicIdType | str | None = sif_field(
        spec=FieldSpec(
            wire="Type",
            scalar=Scalar.TOKEN,
            code=codes.ElectronicIdType,
            kind=Kind.ATTRIBUTE,
            required=True,
        )
    )
    value: str | None = sif_field(
        spec=FieldSpec(wire="", scalar=Scalar.NORMALIZED_STRING, kind=Kind.TEXT, required=True)
    )


@dataclass(slots=True, kw_only=True, repr=False)
class OtherId(SifModel):
    """SIF ``OtherId``.

    Lists an "other" identifier associated with the entity.

    Attributes:
        type: Code that defines the type of this other ID.
        value: The text of the element.
    """

    type: str | None = sif_field(
        spec=FieldSpec(
            wire="Type", scalar=Scalar.NORMALIZED_STRING, kind=Kind.ATTRIBUTE, required=True
        )
    )
    value: str | None = sif_field(
        spec=FieldSpec(wire="", scalar=Scalar.NORMALIZED_STRING, kind=Kind.TEXT, required=True)
    )


@dataclass(slots=True, kw_only=True, repr=False)
class NameOfRecord(SifModel):
    """SIF ``NameOfRecord``.

    Extends BaseNameType to allow for one Type attribute value, indicating the name is the name
    of record; serves as the primary name in some SIF objects, including StudentPersonal.

    Attributes:
        type: Code that specifies what type of name this is. Note that type "LGL" must be used
            here.
        title: A title or prefix associated with the name. If any of: Mr, Mrs, Ms, Miss, Rev,
            Fr, Dr, Prof, Hon, Sir, Lord, Lady - these must be as shown, otherwise free text.
            Note that title is not applicable to learners.
        family_name: Family name. That part of the person's name which is used to describe
            family, clan, tribal group, or marital association. Note that this element is
            required when known. However, it may not be possible to know the family name in
            which case you should add the available information to the FullName element.
        given_name: Given name of the person. Note that this element is required if known.
            However, it may not be possible to know the given name in which case you should add
            the available information to the FullName element.
        middle_name: All other given or middle names, each separated with a single space
            character.
        family_name_first: An indicator used to identify the naming conventions used by some
            predominantly non-European, ethnic or language groups and related to the display
            nature of a name.
        preferred_family_name: The family name preferred most by the person (as written).
        preferred_family_name_first: An indicator used to identify the naming conventions used
            by some predominantly non-European, ethnic or language groups and related to the
            display nature of a name.
        preferred_given_name: The given name preferred most by the person (as written).
        suffix: Textual suffix like PHD, JP, BSc.
        full_name: A free text field for the complete name for display purposes. If this is
            associated with a StudentPersonal,StaffPersonal or StudentContactPersonal record and
            the FamilyName and GivenName are not both specified, then this becomes mandatory.
    """

    type: codes.NameOfRecordType | str | None = sif_field(
        spec=FieldSpec(
            wire="Type",
            scalar=Scalar.TOKEN,
            code=codes.NameOfRecordType,
            kind=Kind.ATTRIBUTE,
            required=True,
        )
    )
    title: str | None = sif_field(
        spec=FieldSpec(wire="Title", scalar=Scalar.NORMALIZED_STRING, nillable=True)
    )
    family_name: str | None = sif_field(
        spec=FieldSpec(wire="FamilyName", scalar=Scalar.NORMALIZED_STRING, nillable=True)
    )
    given_name: str | None = sif_field(
        spec=FieldSpec(wire="GivenName", scalar=Scalar.NORMALIZED_STRING, nillable=True)
    )
    middle_name: str | None = sif_field(
        spec=FieldSpec(wire="MiddleName", scalar=Scalar.NORMALIZED_STRING, nillable=True)
    )
    family_name_first: codes.YesOrNoCategory | str | None = sif_field(
        spec=FieldSpec(
            wire="FamilyNameFirst", scalar=Scalar.TOKEN, code=codes.YesOrNoCategory, nillable=True
        )
    )
    preferred_family_name: str | None = sif_field(
        spec=FieldSpec(wire="PreferredFamilyName", scalar=Scalar.NORMALIZED_STRING, nillable=True)
    )
    preferred_family_name_first: codes.YesOrNoCategory | str | None = sif_field(
        spec=FieldSpec(
            wire="PreferredFamilyNameFirst",
            scalar=Scalar.TOKEN,
            code=codes.YesOrNoCategory,
            nillable=True,
        )
    )
    preferred_given_name: str | None = sif_field(
        spec=FieldSpec(wire="PreferredGivenName", scalar=Scalar.NORMALIZED_STRING, nillable=True)
    )
    suffix: str | None = sif_field(
        spec=FieldSpec(wire="Suffix", scalar=Scalar.NORMALIZED_STRING, nillable=True)
    )
    full_name: str | None = sif_field(
        spec=FieldSpec(wire="FullName", scalar=Scalar.NORMALIZED_STRING, nillable=True)
    )


@dataclass(slots=True, kw_only=True, repr=False)
class OtherName(SifModel):
    """SIF ``OtherName``.

    Extends BaseNameType to allow for Type attribute values excluding "name of record." Used for
    other names to be included in addition to the name of record in objects.

    Attributes:
        type: Code that specifies what type of name this is. Note that type "LGL" is NOT to be
            used here.
        title: A title or prefix associated with the name. If any of: Mr, Mrs, Ms, Miss, Rev,
            Fr, Dr, Prof, Hon, Sir, Lord, Lady - these must be as shown, otherwise free text.
            Note that title is not applicable to learners.
        family_name: Family name. That part of the person's name which is used to describe
            family, clan, tribal group, or marital association. Note that this element is
            required when known. However, it may not be possible to know the family name in
            which case you should add the available information to the FullName element.
        given_name: Given name of the person. Note that this element is required if known.
            However, it may not be possible to know the given name in which case you should add
            the available information to the FullName element.
        middle_name: All other given or middle names, each separated with a single space
            character.
        family_name_first: An indicator used to identify the naming conventions used by some
            predominantly non-European, ethnic or language groups and related to the display
            nature of a name.
        preferred_family_name: The family name preferred most by the person (as written).
        preferred_family_name_first: An indicator used to identify the naming conventions used
            by some predominantly non-European, ethnic or language groups and related to the
            display nature of a name.
        preferred_given_name: The given name preferred most by the person (as written).
        suffix: Textual suffix like PHD, JP, BSc.
        full_name: A free text field for the complete name for display purposes. If this is
            associated with a StudentPersonal,StaffPersonal or StudentContactPersonal record and
            the FamilyName and GivenName are not both specified, then this becomes mandatory.
    """

    type: codes.NameUsageType | str | None = sif_field(
        spec=FieldSpec(
            wire="Type",
            scalar=Scalar.TOKEN,
            code=codes.NameUsageType,
            kind=Kind.ATTRIBUTE,
            required=True,
        )
    )
    title: str | None = sif_field(
        spec=FieldSpec(wire="Title", scalar=Scalar.NORMALIZED_STRING, nillable=True)
    )
    family_name: str | None = sif_field(
        spec=FieldSpec(wire="FamilyName", scalar=Scalar.NORMALIZED_STRING, nillable=True)
    )
    given_name: str | None = sif_field(
        spec=FieldSpec(wire="GivenName", scalar=Scalar.NORMALIZED_STRING, nillable=True)
    )
    middle_name: str | None = sif_field(
        spec=FieldSpec(wire="MiddleName", scalar=Scalar.NORMALIZED_STRING, nillable=True)
    )
    family_name_first: codes.YesOrNoCategory | str | None = sif_field(
        spec=FieldSpec(
            wire="FamilyNameFirst", scalar=Scalar.TOKEN, code=codes.YesOrNoCategory, nillable=True
        )
    )
    preferred_family_name: str | None = sif_field(
        spec=FieldSpec(wire="PreferredFamilyName", scalar=Scalar.NORMALIZED_STRING, nillable=True)
    )
    preferred_family_name_first: codes.YesOrNoCategory | str | None = sif_field(
        spec=FieldSpec(
            wire="PreferredFamilyNameFirst",
            scalar=Scalar.TOKEN,
            code=codes.YesOrNoCategory,
            nillable=True,
        )
    )
    preferred_given_name: str | None = sif_field(
        spec=FieldSpec(wire="PreferredGivenName", scalar=Scalar.NORMALIZED_STRING, nillable=True)
    )
    suffix: str | None = sif_field(
        spec=FieldSpec(wire="Suffix", scalar=Scalar.NORMALIZED_STRING, nillable=True)
    )
    full_name: str | None = sif_field(
        spec=FieldSpec(wire="FullName", scalar=Scalar.NORMALIZED_STRING, nillable=True)
    )


@dataclass(slots=True, kw_only=True, repr=False)
class OtherCode(SifModel):
    """SIF ``OtherCode``.

    Attributes:
        codeset: Describes the OtherCode element content as either a state/province code, a
            local code, other code, or text string.
        value: The text of the element.
    """

    codeset: codes.OtherCodeCodeset | str | None = sif_field(
        spec=FieldSpec(
            wire="Codeset",
            scalar=Scalar.TOKEN,
            code=codes.OtherCodeCodeset,
            kind=Kind.ATTRIBUTE,
            required=True,
        )
    )
    value: str | None = sif_field(
        spec=FieldSpec(wire="", scalar=Scalar.TOKEN, kind=Kind.TEXT, required=True)
    )


@dataclass(slots=True, kw_only=True, repr=False)
class EnglishProficiency(SifModel):
    """SIF ``EnglishProficiency``.

    Attributes:
        code: Person's proficiency in English.
        other_code_list: SIF ``OtherCodeList``.
    """

    code: codes.EnglishProficiency | str | None = sif_field(
        spec=FieldSpec(
            wire="Code", scalar=Scalar.TOKEN, code=codes.EnglishProficiency, required=True
        )
    )
    other_code_list: list[OtherCode] | None = sif_field(
        spec=FieldSpec(
            wire="OtherCodeList",
            model=OtherCode,
            item="OtherCode",
            items_required=True,
            nillable=True,
        )
    )


@dataclass(slots=True, kw_only=True, repr=False)
class LanguageBase(SifModel):
    """SIF ``LanguageBase``.

    Attributes:
        code: The code representing the specific language that an individual uses to
            communicate.
        other_code_list: List of other codes or strings that crosswalk to or serve as
            translations of the Code element paired with this common element. If Code changes
            and OtherCodes are supported, both Code and all associated OtherCode elements must
            be present.
        language_type: An indication of the function and context in which an individual uses a
            language to communicate.
        dialect: Specific dialect of a person's language.
    """

    code: codes.AustralianStandardClassificationOfLanguagesASCL | str | None = sif_field(
        spec=FieldSpec(
            wire="Code",
            scalar=Scalar.TOKEN,
            code=codes.AustralianStandardClassificationOfLanguagesASCL,
            required=True,
        )
    )
    other_code_list: list[OtherCode] | None = sif_field(
        spec=FieldSpec(
            wire="OtherCodeList",
            model=OtherCode,
            item="OtherCode",
            items_required=True,
            nillable=True,
        )
    )
    language_type: codes.LanguageType | str | None = sif_field(
        spec=FieldSpec(
            wire="LanguageType", scalar=Scalar.TOKEN, code=codes.LanguageType, nillable=True
        )
    )
    dialect: str | None = sif_field(
        spec=FieldSpec(wire="Dialect", scalar=Scalar.NORMALIZED_STRING, nillable=True)
    )


@dataclass(slots=True, kw_only=True, repr=False)
class DwellingArrangement(SifModel):
    """SIF ``DwellingArrangement``.

    Setting/environment in which the person resides.

    Attributes:
        code: Code representing the setting/environment in which the person resides
        other_code_list: SIF ``OtherCodeList``.
    """

    code: codes.DwellingArrangement | str | None = sif_field(
        spec=FieldSpec(
            wire="Code", scalar=Scalar.TOKEN, code=codes.DwellingArrangement, required=True
        )
    )
    other_code_list: list[OtherCode] | None = sif_field(
        spec=FieldSpec(
            wire="OtherCodeList",
            model=OtherCode,
            item="OtherCode",
            items_required=True,
            nillable=True,
        )
    )


@dataclass(slots=True, kw_only=True, repr=False)
class Religion(SifModel):
    """SIF ``Religion``.

    Type of Religion if any

    Attributes:
        code: Religion Code
        other_code_list: List of other codes or strings that crosswalk to or serve as
            translations of the Code element paired with this common element. If Code changes
            and OtherCodes are supported, both Code and all associated OtherCode elements must
            be present.
    """

    code: codes.AustralianStandardClassificationOfReligiousGroupsASCRG | str | None = sif_field(
        spec=FieldSpec(
            wire="Code",
            scalar=Scalar.TOKEN,
            code=codes.AustralianStandardClassificationOfReligiousGroupsASCRG,
            required=True,
        )
    )
    other_code_list: list[OtherCode] | None = sif_field(
        spec=FieldSpec(
            wire="OtherCodeList",
            model=OtherCode,
            item="OtherCode",
            items_required=True,
            nillable=True,
        )
    )


@dataclass(slots=True, kw_only=True, repr=False)
class ReligiousEvent(SifModel):
    """SIF ``ReligiousEvent``.

    Attributes:
        type: Religious Event - Currently Free Text
        date: Date of Religious Event
    """

    type: str | None = sif_field(
        spec=FieldSpec(wire="Type", scalar=Scalar.NORMALIZED_STRING, required=True)
    )
    date: dt.date | None = sif_field(spec=FieldSpec(wire="Date", scalar=Scalar.DATE, required=True))


@dataclass(slots=True, kw_only=True, repr=False)
class VisaSubClass(SifModel):
    """SIF ``VisaSubClass``.

    Attributes:
        code: Visa sub class code.
        visa_expiry_date: Expiry Date of Visa if one exists
        ate_expiry_date: Authority to Enroll Expiry Date if one exists. Authority to Enroll
            Expiry date is also required to ensure the validity of a student's enrolment.
        ate_start_date: Authority to Enroll Start Date if one exists. Authority to Enroll Start
            is also required to ensure the validity of a student's enrolment.
        visa_statistical_code: Visa Statistical Code - Can be free text - not necessary to
            validate
    """

    code: codes.VisaSubClass | str | None = sif_field(
        spec=FieldSpec(
            wire="Code",
            scalar=Scalar.STRING,
            code=codes.VisaSubClass,
            open_code=True,
            required=True,
        )
    )
    visa_expiry_date: dt.date | None = sif_field(
        spec=FieldSpec(wire="VisaExpiryDate", scalar=Scalar.DATE, nillable=True)
    )
    ate_expiry_date: dt.date | None = sif_field(
        spec=FieldSpec(wire="ATEExpiryDate", scalar=Scalar.DATE, nillable=True)
    )
    ate_start_date: dt.date | None = sif_field(
        spec=FieldSpec(wire="ATEStartDate", scalar=Scalar.DATE, nillable=True)
    )
    visa_statistical_code: str | None = sif_field(
        spec=FieldSpec(wire="VisaStatisticalCode", scalar=Scalar.NORMALIZED_STRING, nillable=True)
    )


@dataclass(slots=True, kw_only=True, repr=False)
class Passport(SifModel):
    """SIF ``Passport``.

    Information about an individual's passport.

    Attributes:
        number: Passport number.
        expiry_date: Passport expiry date.
        country: Passport country.
    """

    number: str | None = sif_field(
        spec=FieldSpec(wire="Number", scalar=Scalar.TOKEN, required=True)
    )
    expiry_date: dt.date | None = sif_field(
        spec=FieldSpec(wire="ExpiryDate", scalar=Scalar.DATE, nillable=True)
    )
    country: codes.StandardAustralianClassificationOfCountriesSACC | str | None = sif_field(
        spec=FieldSpec(
            wire="Country",
            scalar=Scalar.TOKEN,
            code=codes.StandardAustralianClassificationOfCountriesSACC,
            required=True,
        )
    )


@dataclass(slots=True, kw_only=True, repr=False)
class PrivateHealthInsurance(SifModel):
    """SIF ``PrivateHealthInsurance``.

    Information about an individual's private health insurance.

    Attributes:
        company: Private Health insurer.
        number: Private health insurance number.
    """

    company: str | None = sif_field(
        spec=FieldSpec(wire="Company", scalar=Scalar.TOKEN, required=True)
    )
    number: str | None = sif_field(
        spec=FieldSpec(wire="Number", scalar=Scalar.TOKEN, nillable=True)
    )


@dataclass(slots=True, kw_only=True, repr=False)
class Demographics(SifModel):
    """SIF ``Demographics``.

    Demographics information about the student, contact, staff member, etc.

    Attributes:
        indigenous_status: Whether or not the person identifies themselves as being of
            Aboriginal and/or Torres Strait Islander descent.
        gender: Gender identity as reported by the person: male, female, intersex, or
            self-defined (e.g. non-binary). (From SIF-AU v1.0 in 2009 up to SIF-AU 3.5.0 in
            December 2022, this value was expressed through the element Sex. Renaming the
            element as of of SIF-AU 3.6.0 brings SIF-AU in line with naming practice throughout
            the country.)
        sex: The biological sex of the person. (From SIF-AU v1.0 in 2009 up to SIF-AU 3.5.0 in
            December 2022, this element has been understood to refer to gender identity, "as
            reported by the person", rather than biological sex. As of SIF-AU 3.6.0, that value
            is expressed as Gender instead. We do not anticipate that capturing biological sex
            as opposed to gender identity will be a frequent requirement for school children, so
            that in effect Gender takes over from Sex.)
        birth_date: The person's date of birth.
        date_of_death: The person's date of death.
        deceased: Indicator if the person is known to be deceased.
        birth_date_verification: Means by which the person's birth date was validated.
        place_of_birth: The person's place of birth - like village, town, city etc.
        state_of_birth: The person's state of birth.
        country_of_birth: The person's country of birth.
        countries_of_citizenship: The person's country of citizenship.
        countries_of_residency: The person's country of residency.
        country_arrival_date: Date the person first arrived in the country.
        australian_citizenship_status: The person's citizenship status.
        english_proficiency: Person's proficiency in English.
        language_list: List of languages an individual uses to communicate.
        dwelling_arrangement: Setting/environment in which the person resides.
        religion: Type of Religion if any
        religious_event_list: List of Religious events
        religious_region: Belong to Religious Region - Currently Free Text.
        permanent_resident: Australian Residency Status (Mandatory for Student)
        visa_sub_class: Visa Sub-Class - Can be free text - not necessary to validate
        visa_statistical_code: Visa Statistical Code - Can be free text - not necessary to
            validate
        visa_number: Visa number if one exists
        visa_grant_date: Grant Date of Visa if one exists
        visa_expiry_date: Expiry Date of Visa if one exists
        visa_conditions: Conditions listed on visa by Immigration Department
        visa_study_entitlement: Student's study entitlement as given by Immigration Department
        visa_sub_class_list: List of Visa details if more than one exists.
        passport: Information about individual's passport. applicable in particular to overseas
            students
        lbote: Language Background is Other Than English.
            (http://www.acara.edu.au/verve/_resources/DSM_1.pdf), the LBOTE metric is under
            review. Currently it can be derived from Student and Parents Language Background.
        interpreter_required: Is an interpreter required for the school to communicate with this
            person?
        immunisation_certificate_status: Status of Immunisation Certificate
        cultural_background: Used to indicate cultural background.
        marital_status: The person's marital status.
        medicare_number: Person's Medicare number. Exchange only with permission to do so.
        medicare_position_number: Person's Medicare position number. Exchange only with
            permission to do so.
        medicare_card_holder: Person's Medicare Card Holder name. Exchange only with permission
            to do so.
        private_health_insurance: Details of person's private health insurance.
    """

    indigenous_status: codes.IndigenousStatus | str | None = sif_field(
        spec=FieldSpec(
            wire="IndigenousStatus", scalar=Scalar.TOKEN, code=codes.IndigenousStatus, nillable=True
        )
    )
    gender: codes.SexCode | str | None = sif_field(
        spec=FieldSpec(wire="Gender", scalar=Scalar.TOKEN, code=codes.SexCode, nillable=True)
    )
    sex: codes.SexCode | str | None = sif_field(
        spec=FieldSpec(wire="Sex", scalar=Scalar.TOKEN, code=codes.SexCode, nillable=True)
    )
    birth_date: dt.date | None = sif_field(
        spec=FieldSpec(wire="BirthDate", scalar=Scalar.DATE, nillable=True)
    )
    date_of_death: dt.date | None = sif_field(
        spec=FieldSpec(wire="DateOfDeath", scalar=Scalar.DATE, nillable=True)
    )
    deceased: codes.YesOrNoCategory | str | None = sif_field(
        spec=FieldSpec(
            wire="Deceased", scalar=Scalar.TOKEN, code=codes.YesOrNoCategory, nillable=True
        )
    )
    birth_date_verification: codes.BirthdateVerification | str | None = sif_field(
        spec=FieldSpec(
            wire="BirthDateVerification",
            scalar=Scalar.TOKEN,
            code=codes.BirthdateVerification,
            nillable=True,
        )
    )
    place_of_birth: str | None = sif_field(
        spec=FieldSpec(wire="PlaceOfBirth", scalar=Scalar.NORMALIZED_STRING, nillable=True)
    )
    state_of_birth: codes.StateTerritoryCode | str | None = sif_field(
        spec=FieldSpec(
            wire="StateOfBirth",
            scalar=Scalar.TOKEN,
            code=codes.StateTerritoryCode,
            open_code=True,
            nillable=True,
        )
    )
    country_of_birth: codes.StandardAustralianClassificationOfCountriesSACC | str | None = (
        sif_field(
            spec=FieldSpec(
                wire="CountryOfBirth",
                scalar=Scalar.TOKEN,
                code=codes.StandardAustralianClassificationOfCountriesSACC,
                nillable=True,
            )
        )
    )
    countries_of_citizenship: (
        list[codes.StandardAustralianClassificationOfCountriesSACC | str] | None
    ) = sif_field(
        spec=FieldSpec(
            wire="CountriesOfCitizenship",
            scalar=Scalar.TOKEN,
            code=codes.StandardAustralianClassificationOfCountriesSACC,
            item="CountryOfCitizenship",
            items_required=True,
            nillable=True,
        )
    )
    countries_of_residency: (
        list[codes.StandardAustralianClassificationOfCountriesSACC | str] | None
    ) = sif_field(
        spec=FieldSpec(
            wire="CountriesOfResidency",
            scalar=Scalar.TOKEN,
            code=codes.StandardAustralianClassificationOfCountriesSACC,
            item="CountryOfResidency",
            items_required=True,
            nillable=True,
        )
    )
    country_arrival_date: dt.date | None = sif_field(
        spec=FieldSpec(wire="CountryArrivalDate", scalar=Scalar.DATE, nillable=True)
    )
    australian_citizenship_status: codes.AustralianCitizenshipStatus | str | None = sif_field(
        spec=FieldSpec(
            wire="AustralianCitizenshipStatus",
            scalar=Scalar.TOKEN,
            code=codes.AustralianCitizenshipStatus,
            nillable=True,
        )
    )
    english_proficiency: EnglishProficiency | None = sif_field(
        spec=FieldSpec(wire="EnglishProficiency", model=EnglishProficiency, nillable=True)
    )
    language_list: list[LanguageBase] | None = sif_field(
        spec=FieldSpec(
            wire="LanguageList",
            model=LanguageBase,
            item="Language",
            items_required=True,
            nillable=True,
        )
    )
    dwelling_arrangement: DwellingArrangement | None = sif_field(
        spec=FieldSpec(wire="DwellingArrangement", model=DwellingArrangement, nillable=True)
    )
    religion: Religion | None = sif_field(
        spec=FieldSpec(wire="Religion", model=Religion, nillable=True)
    )
    religious_event_list: list[ReligiousEvent] | None = sif_field(
        spec=FieldSpec(
            wire="ReligiousEventList", model=ReligiousEvent, item="ReligiousEvent", nillable=True
        )
    )
    religious_region: str | None = sif_field(
        spec=FieldSpec(wire="ReligiousRegion", scalar=Scalar.NORMALIZED_STRING, nillable=True)
    )
    permanent_resident: codes.PermanentResidentStatus | str | None = sif_field(
        spec=FieldSpec(
            wire="PermanentResident",
            scalar=Scalar.TOKEN,
            code=codes.PermanentResidentStatus,
            nillable=True,
        )
    )
    visa_sub_class: codes.VisaSubClass | str | None = sif_field(
        spec=FieldSpec(
            wire="VisaSubClass",
            scalar=Scalar.STRING,
            code=codes.VisaSubClass,
            open_code=True,
            nillable=True,
        )
    )
    visa_statistical_code: str | None = sif_field(
        spec=FieldSpec(wire="VisaStatisticalCode", scalar=Scalar.NORMALIZED_STRING, nillable=True)
    )
    visa_number: str | None = sif_field(
        spec=FieldSpec(wire="VisaNumber", scalar=Scalar.TOKEN, nillable=True)
    )
    visa_grant_date: dt.date | None = sif_field(
        spec=FieldSpec(wire="VisaGrantDate", scalar=Scalar.DATE, nillable=True)
    )
    visa_expiry_date: dt.date | None = sif_field(
        spec=FieldSpec(wire="VisaExpiryDate", scalar=Scalar.DATE, nillable=True)
    )
    visa_conditions: str | None = sif_field(
        spec=FieldSpec(wire="VisaConditions", scalar=Scalar.NORMALIZED_STRING, nillable=True)
    )
    visa_study_entitlement: codes.VisaStudyEntitlement | str | None = sif_field(
        spec=FieldSpec(
            wire="VisaStudyEntitlement",
            scalar=Scalar.TOKEN,
            code=codes.VisaStudyEntitlement,
            nillable=True,
        )
    )
    visa_sub_class_list: list[VisaSubClass] | None = sif_field(
        spec=FieldSpec(
            wire="VisaSubClassList", model=VisaSubClass, item="VisaSubClass", nillable=True
        )
    )
    passport: Passport | None = sif_field(
        spec=FieldSpec(wire="Passport", model=Passport, nillable=True)
    )
    lbote: codes.YesOrNoCategory | str | None = sif_field(
        spec=FieldSpec(wire="LBOTE", scalar=Scalar.TOKEN, code=codes.YesOrNoCategory, nillable=True)
    )
    interpreter_required: codes.YesOrNoCategory | str | None = sif_field(
        spec=FieldSpec(
            wire="InterpreterRequired",
            scalar=Scalar.TOKEN,
            code=codes.YesOrNoCategory,
            nillable=True,
        )
    )
    immunisation_certificate_status: codes.ImmunisationCertificateStatus | str | None = sif_field(
        spec=FieldSpec(
            wire="ImmunisationCertificateStatus",
            scalar=Scalar.TOKEN,
            code=codes.ImmunisationCertificateStatus,
            nillable=True,
        )
    )
    cultural_background: (
        codes.AustralianStandardClassificationOfCulturalAndEthnicGroupsASCCEG | str | None
    ) = sif_field(
        spec=FieldSpec(
            wire="CulturalBackground",
            scalar=Scalar.TOKEN,
            code=codes.AustralianStandardClassificationOfCulturalAndEthnicGroupsASCCEG,
            nillable=True,
        )
    )
    marital_status: codes.MaritalStatusAIHW | str | None = sif_field(
        spec=FieldSpec(
            wire="MaritalStatus", scalar=Scalar.TOKEN, code=codes.MaritalStatusAIHW, nillable=True
        )
    )
    medicare_number: str | None = sif_field(
        spec=FieldSpec(wire="MedicareNumber", scalar=Scalar.NORMALIZED_STRING, nillable=True)
    )
    medicare_position_number: str | None = sif_field(
        spec=FieldSpec(
            wire="MedicarePositionNumber", scalar=Scalar.NORMALIZED_STRING, nillable=True
        )
    )
    medicare_card_holder: str | None = sif_field(
        spec=FieldSpec(wire="MedicareCardHolder", scalar=Scalar.NORMALIZED_STRING, nillable=True)
    )
    private_health_insurance: PrivateHealthInsurance | None = sif_field(
        spec=FieldSpec(wire="PrivateHealthInsurance", model=PrivateHealthInsurance, nillable=True)
    )


@dataclass(slots=True, kw_only=True, repr=False)
class AddressStreet(SifModel):
    """SIF ``AddressStreet``.

    The street element is a complex element and breaks the street down into several parts.
    (Allow for PO Box here)

    Attributes:
        line1: Address line 1.
        line2: Address line 2.
        line3: Address line 3.
        complex: Name of the complex.
        street_number: The address number assigned to the building.
        street_prefix: Street prefix like NE
        street_name: The name of the street.
        street_type: The type of street. For example, Lane, Blvd., Ave., etc.
        street_suffix: Street suffix like SW.
        apartment_type: Type of apartment, for example, Suite.
        apartment_number_prefix: Apartment number prefix.
        apartment_number: The number of the apartment.
        apartment_number_suffix: Apartment number suffix.
    """

    line1: str | None = sif_field(
        spec=FieldSpec(wire="Line1", scalar=Scalar.NORMALIZED_STRING, nillable=True)
    )
    line2: str | None = sif_field(
        spec=FieldSpec(wire="Line2", scalar=Scalar.NORMALIZED_STRING, nillable=True)
    )
    line3: str | None = sif_field(
        spec=FieldSpec(wire="Line3", scalar=Scalar.NORMALIZED_STRING, nillable=True)
    )
    complex: str | None = sif_field(
        spec=FieldSpec(wire="Complex", scalar=Scalar.NORMALIZED_STRING, nillable=True)
    )
    street_number: str | None = sif_field(
        spec=FieldSpec(wire="StreetNumber", scalar=Scalar.NORMALIZED_STRING, nillable=True)
    )
    street_prefix: str | None = sif_field(
        spec=FieldSpec(wire="StreetPrefix", scalar=Scalar.NORMALIZED_STRING, nillable=True)
    )
    street_name: str | None = sif_field(
        spec=FieldSpec(wire="StreetName", scalar=Scalar.NORMALIZED_STRING, nillable=True)
    )
    street_type: str | None = sif_field(
        spec=FieldSpec(wire="StreetType", scalar=Scalar.NORMALIZED_STRING, nillable=True)
    )
    street_suffix: str | None = sif_field(
        spec=FieldSpec(wire="StreetSuffix", scalar=Scalar.NORMALIZED_STRING, nillable=True)
    )
    apartment_type: str | None = sif_field(
        spec=FieldSpec(wire="ApartmentType", scalar=Scalar.NORMALIZED_STRING, nillable=True)
    )
    apartment_number_prefix: str | None = sif_field(
        spec=FieldSpec(wire="ApartmentNumberPrefix", scalar=Scalar.NORMALIZED_STRING, nillable=True)
    )
    apartment_number: str | None = sif_field(
        spec=FieldSpec(wire="ApartmentNumber", scalar=Scalar.NORMALIZED_STRING, nillable=True)
    )
    apartment_number_suffix: str | None = sif_field(
        spec=FieldSpec(wire="ApartmentNumberSuffix", scalar=Scalar.NORMALIZED_STRING, nillable=True)
    )


@dataclass(slots=True, kw_only=True, repr=False)
class GridLocation(SifModel):
    """SIF ``GridLocation``.

    This element contains a map location. The GridLocation element is utilized within the
    Address element.

    Attributes:
        latitude: Latitude in decimal degrees.
        longitude: Longitude in decimal degrees.
    """

    latitude: Decimal | None = sif_field(
        spec=FieldSpec(
            wire="Latitude", scalar=Scalar.DECIMAL, minimum=-90, maximum=90, required=True
        )
    )
    longitude: Decimal | None = sif_field(
        spec=FieldSpec(
            wire="Longitude", scalar=Scalar.DECIMAL, minimum=-180, maximum=180, required=True
        )
    )


@dataclass(slots=True, kw_only=True, repr=False)
class MapReference(SifModel):
    """SIF ``MapReference``.

    A Map Reference in x-y co-ordinates.

    Attributes:
        type: Type map reference
        x_coordinate: X Co-ordinate of reference
        y_coordinate: Y Co-ordinate of reference
        map_number: Map Number of the Reference, if available, alphanumeric.
    """

    type: str | None = sif_field(
        spec=FieldSpec(
            wire="Type", scalar=Scalar.NORMALIZED_STRING, kind=Kind.ATTRIBUTE, required=True
        )
    )
    x_coordinate: str | None = sif_field(
        spec=FieldSpec(wire="XCoordinate", scalar=Scalar.NORMALIZED_STRING, required=True)
    )
    y_coordinate: str | None = sif_field(
        spec=FieldSpec(wire="YCoordinate", scalar=Scalar.NORMALIZED_STRING, required=True)
    )
    map_number: str | None = sif_field(
        spec=FieldSpec(wire="MapNumber", scalar=Scalar.NORMALIZED_STRING, nillable=True)
    )


@dataclass(slots=True, kw_only=True, repr=False)
class StatisticalArea(SifModel):
    """SIF ``StatisticalArea``.

    The Australian Standard Geographical Classification (ASGC) has now been replaced with the
    Australian Statistical Geography Standard (ASGS). The level and method that this is
    collected would need to be discussed as the lowest level is now a lot lower than the
    previous classification to allow for more accurate data analysis and reporting. There are
    different levels of spatial unit references by this code set and a MeshBlock refers to the
    lowest level of this classification. The spatial unit should be validated against the
    correct classification which is being elaborated upon. The referenced levels are coded in
    these volumes of ABS 1270

    Attributes:
        spatial_unit_type: Type of Spatial Unit contained within the StatisticalArea Element
        value: The text of the element.
    """

    spatial_unit_type: codes.StatisticalAreaSpatialUnitType | str | None = sif_field(
        spec=FieldSpec(
            wire="SpatialUnitType",
            scalar=Scalar.TOKEN,
            code=codes.StatisticalAreaSpatialUnitType,
            kind=Kind.ATTRIBUTE,
            required=True,
        )
    )
    value: str | None = sif_field(
        spec=FieldSpec(wire="", scalar=Scalar.NORMALIZED_STRING, kind=Kind.TEXT, required=True)
    )


@dataclass(slots=True, kw_only=True, repr=False)
class Address(SifModel):
    """SIF ``Address``.

    This element contains address data.

    Attributes:
        type: Code that defines the location of the address. Note: A subset of specific valid
            values for each instance in a data object may be listed in that object.
        role: A facet of Address
        effective_from_date: Date the address became active.
        effective_to_date: Date the address ceases to be active.
        street: The street element is a complex element and breaks the street down into several
            parts. (Allow for PO Box here)
        city: The city part of the address.
        state_province: The state or province code. StateTerritory Code only applicable if an
            Australian Address. Conditional- If Australian Address this is mandatory.
        country: The country code.
        postal_code: The ZIP/postal code.
        grid_location: The location of the address.
        map_reference: A Map Reference in x-y co-ordinates.
        radio_contact: UHF Radio frequency or channel used for contact eg: 477MHz or CH60
        community: This element is used to describe a Community that is associated with the
            instance of the address.
        local_id: This is the LocalId of the specific address if it can be provided.
        address_global_uid: This is the GUID generated by the Provider system. Where it is
            available to be provided, the globally unique identifier links together separate
            instances of the Address Common Element which reference the same physical address.
        statistical_areas: A list of Statistical Areas associated with an address that will be
            referenced back to ABS 1270. Only applicable to a physical address, e.g. not
            relevant for a Post Office Box.
    """

    type: codes.AddressType | str | None = sif_field(
        spec=FieldSpec(
            wire="Type",
            scalar=Scalar.TOKEN,
            code=codes.AddressType,
            kind=Kind.ATTRIBUTE,
            required=True,
        )
    )
    role: codes.AddressRole | str | None = sif_field(
        spec=FieldSpec(
            wire="Role",
            scalar=Scalar.TOKEN,
            code=codes.AddressRole,
            kind=Kind.ATTRIBUTE,
            required=True,
        )
    )
    effective_from_date: dt.date | None = sif_field(
        spec=FieldSpec(wire="EffectiveFromDate", scalar=Scalar.DATE, nillable=True)
    )
    effective_to_date: dt.date | None = sif_field(
        spec=FieldSpec(wire="EffectiveToDate", scalar=Scalar.DATE, nillable=True)
    )
    street: AddressStreet | None = sif_field(
        spec=FieldSpec(wire="Street", model=AddressStreet, required=True)
    )
    city: str | None = sif_field(
        spec=FieldSpec(wire="City", scalar=Scalar.NORMALIZED_STRING, required=True)
    )
    state_province: codes.StateTerritoryCode | str | None = sif_field(
        spec=FieldSpec(
            wire="StateProvince",
            scalar=Scalar.TOKEN,
            code=codes.StateTerritoryCode,
            open_code=True,
            nillable=True,
        )
    )
    country: codes.StandardAustralianClassificationOfCountriesSACC | str | None = sif_field(
        spec=FieldSpec(
            wire="Country",
            scalar=Scalar.TOKEN,
            code=codes.StandardAustralianClassificationOfCountriesSACC,
            nillable=True,
        )
    )
    postal_code: str | None = sif_field(
        spec=FieldSpec(wire="PostalCode", scalar=Scalar.NORMALIZED_STRING, required=True)
    )
    grid_location: GridLocation | None = sif_field(
        spec=FieldSpec(wire="GridLocation", model=GridLocation, nillable=True)
    )
    map_reference: MapReference | None = sif_field(
        spec=FieldSpec(wire="MapReference", model=MapReference, nillable=True)
    )
    radio_contact: str | None = sif_field(
        spec=FieldSpec(wire="RadioContact", scalar=Scalar.STRING, nillable=True)
    )
    community: str | None = sif_field(
        spec=FieldSpec(wire="Community", scalar=Scalar.NORMALIZED_STRING, nillable=True)
    )
    local_id: str | None = sif_field(
        spec=FieldSpec(wire="LocalId", scalar=Scalar.NORMALIZED_STRING, nillable=True)
    )
    address_global_uid: str | None = sif_field(
        spec=FieldSpec(
            wire="AddressGlobalUID",
            scalar=Scalar.TOKEN,
            pattern="[a-fA-F0-9]{8}-[a-fA-F0-9]{4}-[a-fA-F0-9]{4}-[a-fA-F0-9]{4}-[a-fA-F0-9]{12}",
            nillable=True,
        )
    )
    statistical_areas: list[StatisticalArea] | None = sif_field(
        spec=FieldSpec(
            wire="StatisticalAreas", model=StatisticalArea, item="StatisticalArea", nillable=True
        )
    )


@dataclass(slots=True, kw_only=True, repr=False)
class PhoneNumber(SifModel):
    """SIF ``PhoneNumber``.

    This element represents a phone number and occurs within objects such as StudentPersonal,
    StaffPersonal, etc.

    Attributes:
        type: Code that specifies what type of phone number this is. Note: A subset of valid
            values may be specified in data objects.
        number: Phone number. Free-form, but typical Australian formats include:
        extension: Phone number extension.
        listed_status: Indicates whether or not the phone number is available to the public.
        preference: Preference number indicating an order in which phone numbers should be used
            when contacting person.
    """

    type: codes.TelephoneNumberType | str | None = sif_field(
        spec=FieldSpec(
            wire="Type",
            scalar=Scalar.TOKEN,
            code=codes.TelephoneNumberType,
            kind=Kind.ATTRIBUTE,
            required=True,
        )
    )
    number: str | None = sif_field(
        spec=FieldSpec(wire="Number", scalar=Scalar.NORMALIZED_STRING, required=True)
    )
    extension: str | None = sif_field(
        spec=FieldSpec(wire="Extension", scalar=Scalar.NORMALIZED_STRING, nillable=True)
    )
    listed_status: codes.YesOrNoCategory | str | None = sif_field(
        spec=FieldSpec(
            wire="ListedStatus", scalar=Scalar.TOKEN, code=codes.YesOrNoCategory, nillable=True
        )
    )
    preference: int | None = sif_field(
        spec=FieldSpec(wire="Preference", scalar=Scalar.UNSIGNED_INT, nillable=True)
    )


@dataclass(slots=True, kw_only=True, repr=False)
class Email(SifModel):
    """SIF ``Email``.

    This element represents an e-mail address of one of a number of types and occurs in objects
    such as StudentPersonal, StaffPersonal, StudentContactPersonal, etc.

    Attributes:
        type: This attribute specifies the type of e-mail address.
        value: The text of the element.
    """

    type: codes.EmailType | str | None = sif_field(
        spec=FieldSpec(
            wire="Type",
            scalar=Scalar.TOKEN,
            code=codes.EmailType,
            kind=Kind.ATTRIBUTE,
            required=True,
        )
    )
    value: str | None = sif_field(
        spec=FieldSpec(wire="", scalar=Scalar.NORMALIZED_STRING, kind=Kind.TEXT, required=True)
    )


@dataclass(slots=True, kw_only=True, repr=False)
class HouseholdContactInfo(SifModel):
    """SIF ``HouseholdContactInfo``.

    Common element used to supply information about a particular household a person is a member
    of.

    Attributes:
        preference_number: Priority of Household Contact in relation to this Person.
        household_contact_id: Local Household Id
        household_salutation: Salutation to be used in addressing this household.
        address_list: The person's address(es).
        email_list: List of Email elements.
        phone_number_list: List of PhoneNumber elements.
    """

    preference_number: int | None = sif_field(
        spec=FieldSpec(wire="PreferenceNumber", scalar=Scalar.UNSIGNED_INT, nillable=True)
    )
    household_contact_id: str | None = sif_field(
        spec=FieldSpec(wire="HouseholdContactId", scalar=Scalar.NORMALIZED_STRING, nillable=True)
    )
    household_salutation: str | None = sif_field(
        spec=FieldSpec(wire="HouseholdSalutation", scalar=Scalar.NORMALIZED_STRING, nillable=True)
    )
    address_list: list[Address] | None = sif_field(
        spec=FieldSpec(
            wire="AddressList", model=Address, item="Address", items_required=True, nillable=True
        )
    )
    email_list: list[Email] | None = sif_field(
        spec=FieldSpec(
            wire="EmailList", model=Email, item="Email", items_required=True, nillable=True
        )
    )
    phone_number_list: list[PhoneNumber] | None = sif_field(
        spec=FieldSpec(
            wire="PhoneNumberList",
            model=PhoneNumber,
            item="PhoneNumber",
            items_required=True,
            nillable=True,
        )
    )


@dataclass(slots=True, kw_only=True, repr=False)
class PersonInfo(SifModel):
    """SIF ``PersonInfo``.

    Attributes:
        name: The name of the person. Note: Type attribute value of LGL must be used here.
        other_names: Previous, alternate or other names or aliases associated with the person.
        demographics: Demographic information about the person.
        address_list: The person's address(es).
        phone_number_list: The person's phone number(s).
        email_list: The person's e-mail address(es).
        household_contact_info_list: The person's household/s contact information.
    """

    name: NameOfRecord | None = sif_field(
        spec=FieldSpec(wire="Name", model=NameOfRecord, required=True)
    )
    other_names: list[OtherName] | None = sif_field(
        spec=FieldSpec(
            wire="OtherNames", model=OtherName, item="Name", items_required=True, nillable=True
        )
    )
    demographics: Demographics | None = sif_field(
        spec=FieldSpec(wire="Demographics", model=Demographics, nillable=True)
    )
    address_list: list[Address] | None = sif_field(
        spec=FieldSpec(
            wire="AddressList", model=Address, item="Address", items_required=True, nillable=True
        )
    )
    phone_number_list: list[PhoneNumber] | None = sif_field(
        spec=FieldSpec(
            wire="PhoneNumberList",
            model=PhoneNumber,
            item="PhoneNumber",
            items_required=True,
            nillable=True,
        )
    )
    email_list: list[Email] | None = sif_field(
        spec=FieldSpec(
            wire="EmailList", model=Email, item="Email", items_required=True, nillable=True
        )
    )
    household_contact_info_list: list[HouseholdContactInfo] | None = sif_field(
        spec=FieldSpec(
            wire="HouseholdContactInfoList",
            model=HouseholdContactInfo,
            item="HouseholdContactInfo",
            items_required=True,
            nillable=True,
        )
    )


@dataclass(slots=True, kw_only=True, repr=False)
class YearLevel(SifModel):
    """SIF ``YearLevel``.

    Year or academic level.

    Attributes:
        code: Code representing the year level.
    """

    code: codes.YearLevelCode | str | None = sif_field(
        spec=FieldSpec(wire="Code", scalar=Scalar.TOKEN, code=codes.YearLevelCode, required=True)
    )


@dataclass(slots=True, kw_only=True, repr=False)
class StudentMostRecentContainer(SifModel):
    """SIF ``StudentMostRecentContainer``.

    Container for elements reflecting the most recent enrollment of a student. If the student is
    currently enrolled in the district, the elements contain current information.

    Attributes:
        school_local_id: Local identifier representing the school in which the student is or was
            most recently enrolled in the district.
        homeroom_local_id: Local identifier representing the current or most recent homeroom in
            which the student is or was most recently assigned in the district. Use the value
            from RoomInfo/HomeroomNumber if supported. If not supported, use the value from
            RoomInfo/RoomNumber. If neither is supported, use the most appropriate value from
            the agent's application.
        year_level: The current or most recent year level of the student.
        fte: Full-time equivalent numeric value of the student's course load during this
            enrollment, expressed in decimal form, where 1.00 represents a full-time enrollment.
        parent1_language: Main language spoken by parent 1 at home, other than English.
        parent2_language: Main language spoken by parent 2 at home, other than English.
        parent1_employment_type: Code that defines employment type of Parent1. This is
            compulsory if being used for MCEECDYA reporting.
        parent2_employment_type: Code that defines employment type of Parent2. This is
            compulsory if being used for MCEECDYA reporting.
        parent1_school_education_level: The highest level of education completed by Parent1.
        parent2_school_education_level: The highest level of education completed by Parent2.
        parent1_non_school_education: This reflects the level of Parent1's Non-School Education.
        parent2_non_school_education: This reflects the level of Parent2's Non-School Education.
        local_campus_id: Local identifier for a specific campus Id. This may be the same as the
            school local Id, but is expected to be supplied only if the school does in fact have
            distinct campuses.
        school_acara_id: Identifier of the school in which the student is or was most recently
            enrolled in the district, as assigned in the Australian School List.
        test_level: Values: 3,5,7,9. The test level that the student is registering for.
        homegroup: The name of the homegroup the student enrollment belongs to.
        class_code: The name of the class code the student belongs to, for the purposes of
            NAPLAN registration.
        membership_type: The type of this enrollment as it relates to the school identified in
            SchoolInfoRefId.
        ffpos: Enrolled Full-fee Paying Overseas Student (FFPOS) Status. Enrolment Frame Element
            10 NSCC Collection.
        reporting_school_id: This is the school ACARAId to which student's report is to be made
            available.
        other_enrollment_school_acara_id: ACARAId of other school that student is enrolled in,
            if known, as assigned in the Australian School List.
        other_school_name: If this student is enrolled in another school, details of other
            school.
        disability_level_of_adjustment: Level of Adjustment made for a student's disability.
            None if there is no adjustment.
        disability_category: Category of a student's disability. None if no disability.
        census_age: Age of the Student calculated for Non-gov Census reporting.
        distance_education_student: Is this student a Distance Education Student for Non-gov
            Census reporting.
        boarding_status: Is this student a Boarding or Day Student for AG Collection reporting?
    """

    school_local_id: str | None = sif_field(
        spec=FieldSpec(wire="SchoolLocalId", scalar=Scalar.NORMALIZED_STRING, nillable=True)
    )
    homeroom_local_id: str | None = sif_field(
        spec=FieldSpec(wire="HomeroomLocalId", scalar=Scalar.NORMALIZED_STRING, nillable=True)
    )
    year_level: YearLevel | None = sif_field(
        spec=FieldSpec(wire="YearLevel", model=YearLevel, nillable=True)
    )
    fte: str | None = sif_field(
        spec=FieldSpec(
            wire="FTE", scalar=Scalar.TOKEN, pattern="0|1|1\\.00?|0\\.[0-9][0-9]?", nillable=True
        )
    )
    parent1_language: codes.AustralianStandardClassificationOfLanguagesASCL | str | None = (
        sif_field(
            spec=FieldSpec(
                wire="Parent1Language",
                scalar=Scalar.TOKEN,
                code=codes.AustralianStandardClassificationOfLanguagesASCL,
                nillable=True,
            )
        )
    )
    parent2_language: codes.AustralianStandardClassificationOfLanguagesASCL | str | None = (
        sif_field(
            spec=FieldSpec(
                wire="Parent2Language",
                scalar=Scalar.TOKEN,
                code=codes.AustralianStandardClassificationOfLanguagesASCL,
                nillable=True,
            )
        )
    )
    parent1_employment_type: codes.EmploymentType | str | None = sif_field(
        spec=FieldSpec(
            wire="Parent1EmploymentType",
            scalar=Scalar.TOKEN,
            code=codes.EmploymentType,
            nillable=True,
        )
    )
    parent2_employment_type: codes.EmploymentType | str | None = sif_field(
        spec=FieldSpec(
            wire="Parent2EmploymentType",
            scalar=Scalar.TOKEN,
            code=codes.EmploymentType,
            nillable=True,
        )
    )
    parent1_school_education_level: codes.SchoolEducationLevelType | str | None = sif_field(
        spec=FieldSpec(
            wire="Parent1SchoolEducationLevel",
            scalar=Scalar.TOKEN,
            code=codes.SchoolEducationLevelType,
            nillable=True,
        )
    )
    parent2_school_education_level: codes.SchoolEducationLevelType | str | None = sif_field(
        spec=FieldSpec(
            wire="Parent2SchoolEducationLevel",
            scalar=Scalar.TOKEN,
            code=codes.SchoolEducationLevelType,
            nillable=True,
        )
    )
    parent1_non_school_education: codes.NonSchoolEducation | str | None = sif_field(
        spec=FieldSpec(
            wire="Parent1NonSchoolEducation",
            scalar=Scalar.TOKEN,
            code=codes.NonSchoolEducation,
            nillable=True,
        )
    )
    parent2_non_school_education: codes.NonSchoolEducation | str | None = sif_field(
        spec=FieldSpec(
            wire="Parent2NonSchoolEducation",
            scalar=Scalar.TOKEN,
            code=codes.NonSchoolEducation,
            nillable=True,
        )
    )
    local_campus_id: str | None = sif_field(
        spec=FieldSpec(wire="LocalCampusId", scalar=Scalar.NORMALIZED_STRING, nillable=True)
    )
    school_acara_id: str | None = sif_field(
        spec=FieldSpec(wire="SchoolACARAId", scalar=Scalar.NORMALIZED_STRING, nillable=True)
    )
    test_level: YearLevel | None = sif_field(
        spec=FieldSpec(wire="TestLevel", model=YearLevel, nillable=True)
    )
    homegroup: str | None = sif_field(
        spec=FieldSpec(wire="Homegroup", scalar=Scalar.NORMALIZED_STRING, nillable=True)
    )
    class_code: str | None = sif_field(
        spec=FieldSpec(wire="ClassCode", scalar=Scalar.NORMALIZED_STRING, nillable=True)
    )
    membership_type: codes.SchoolEnrollmentType | str | None = sif_field(
        spec=FieldSpec(
            wire="MembershipType",
            scalar=Scalar.TOKEN,
            code=codes.SchoolEnrollmentType,
            nillable=True,
        )
    )
    ffpos: codes.FFPOSStatusCode | str | None = sif_field(
        spec=FieldSpec(wire="FFPOS", scalar=Scalar.TOKEN, code=codes.FFPOSStatusCode, nillable=True)
    )
    reporting_school_id: str | None = sif_field(
        spec=FieldSpec(wire="ReportingSchoolId", scalar=Scalar.NORMALIZED_STRING, nillable=True)
    )
    other_enrollment_school_acara_id: str | None = sif_field(
        spec=FieldSpec(
            wire="OtherEnrollmentSchoolACARAId", scalar=Scalar.NORMALIZED_STRING, nillable=True
        )
    )
    other_school_name: str | None = sif_field(
        spec=FieldSpec(wire="OtherSchoolName", scalar=Scalar.NORMALIZED_STRING, nillable=True)
    )
    disability_level_of_adjustment: (
        codes.StudentMostRecentContainerDisabilityLevelOfAdjustment | str | None
    ) = sif_field(
        spec=FieldSpec(
            wire="DisabilityLevelOfAdjustment",
            scalar=Scalar.TOKEN,
            code=codes.StudentMostRecentContainerDisabilityLevelOfAdjustment,
            nillable=True,
        )
    )
    disability_category: codes.StudentMostRecentContainerDisabilityCategory | str | None = (
        sif_field(
            spec=FieldSpec(
                wire="DisabilityCategory",
                scalar=Scalar.TOKEN,
                code=codes.StudentMostRecentContainerDisabilityCategory,
                nillable=True,
            )
        )
    )
    census_age: int | None = sif_field(
        spec=FieldSpec(wire="CensusAge", scalar=Scalar.INTEGER, nillable=True)
    )
    distance_education_student: codes.YesOrNoCategory | str | None = sif_field(
        spec=FieldSpec(
            wire="DistanceEducationStudent",
            scalar=Scalar.TOKEN,
            code=codes.YesOrNoCategory,
            nillable=True,
        )
    )
    boarding_status: codes.Boarding | str | None = sif_field(
        spec=FieldSpec(
            wire="BoardingStatus", scalar=Scalar.TOKEN, code=codes.Boarding, nillable=True
        )
    )


@dataclass(slots=True, kw_only=True, repr=False)
class LocalCode(SifModel):
    """SIF ``LocalCode``.

    Attributes:
        localised_code: A state/province code, local code, other code or a text string that
            crosswalks to or serves as a translation of an associated Code element.
        description: A Description of the LocalisedCode this represents.
        element: Identifies the element that requires local values.
        list_index: If this local value is associated with a list, what element in the list does
            this refer to? 1 = First element in the list.
    """

    localised_code: str | None = sif_field(
        spec=FieldSpec(wire="LocalisedCode", scalar=Scalar.TOKEN, required=True)
    )
    description: str | None = sif_field(
        spec=FieldSpec(wire="Description", scalar=Scalar.TOKEN, nillable=True)
    )
    element: str | None = sif_field(
        spec=FieldSpec(wire="Element", scalar=Scalar.NORMALIZED_STRING, nillable=True)
    )
    list_index: int | None = sif_field(
        spec=FieldSpec(wire="ListIndex", scalar=Scalar.INTEGER, nillable=True)
    )


@dataclass(slots=True, kw_only=True, repr=False)
class SpanGap(SifModel):
    """SIF ``SpanGap``.

    This structure is designed to represent a gap in the parent time period defined by

    Attributes:
        start_date_time: Start Date and Time of gap in timespan
        end_date_time: End Date and Time of gap in timespan
    """

    start_date_time: dt.datetime | None = sif_field(
        spec=FieldSpec(wire="StartDateTime", scalar=Scalar.DATE_TIME, nillable=True)
    )
    end_date_time: dt.datetime | None = sif_field(
        spec=FieldSpec(wire="EndDateTime", scalar=Scalar.DATE_TIME, nillable=True)
    )


@dataclass(slots=True, kw_only=True, repr=False)
class TimeElement(SifModel):
    """SIF ``TimeElement``.

    A common metadata element designed to contain time data relating to the validity of the
    object.

    Attributes:
        start_date_time: Start Date associated with object (e.g. for object validity)
        end_date_time: End Date associated with object (e.g. for object validity)
        span_gaps: A container element for holding multiple possible span gaps.
        is_current: This element allows for the system to tag an object as being explicitly
            current at the time it is sent. Although the baseline assumption in SIF is that
            objects are always current (default value is typically
    """

    start_date_time: dt.datetime | None = sif_field(
        spec=FieldSpec(wire="StartDateTime", scalar=Scalar.DATE_TIME, nillable=True)
    )
    end_date_time: dt.datetime | None = sif_field(
        spec=FieldSpec(wire="EndDateTime", scalar=Scalar.DATE_TIME, nillable=True)
    )
    span_gaps: list[SpanGap] | None = sif_field(
        spec=FieldSpec(wire="SpanGaps", model=SpanGap, item="SpanGap", nillable=True)
    )
    is_current: bool | None = sif_field(
        spec=FieldSpec(wire="IsCurrent", scalar=Scalar.BOOLEAN, required=True)
    )


@dataclass(slots=True, kw_only=True, repr=False)
class LifeCycleCreator(SifModel):
    """SIF ``LifeCycleCreator``.

    Information about the Creator

    Attributes:
        name: Human-readable name of the data's creator. If the object contains system-generated
            data, the name should identify the creating service or application.
        id: Unique identifier of the creator. An email address or URI could be used here.
    """

    name: str | None = sif_field(
        spec=FieldSpec(wire="Name", scalar=Scalar.NORMALIZED_STRING, required=True)
    )
    id: str | None = sif_field(
        spec=FieldSpec(wire="ID", scalar=Scalar.NORMALIZED_STRING, required=True)
    )


@dataclass(slots=True, kw_only=True, repr=False)
class Created(SifModel):
    """SIF ``Created``.

    When the object was created by whom. This is a more persistent creation date than the
    date/time in the object's

    Attributes:
        date_time: Date and time object was created.
        creators: List of Creators.
    """

    date_time: dt.datetime | None = sif_field(
        spec=FieldSpec(wire="DateTime", scalar=Scalar.DATE_TIME, required=True)
    )
    creators: list[LifeCycleCreator] | None = sif_field(
        spec=FieldSpec(
            wire="Creators",
            model=LifeCycleCreator,
            item="Creator",
            items_required=True,
            nillable=True,
        )
    )


@dataclass(slots=True, kw_only=True, repr=False)
class Modified(SifModel):
    """SIF ``Modified``.

    A single modification event.

    Attributes:
        by: Identifier of the system or person that modified the data.
        date_time: The date/time the modification occurred.
        description: Human readable description of the data modifications.
    """

    by: str | None = sif_field(
        spec=FieldSpec(wire="By", scalar=Scalar.NORMALIZED_STRING, required=True)
    )
    date_time: dt.datetime | None = sif_field(
        spec=FieldSpec(wire="DateTime", scalar=Scalar.DATE_TIME, required=True)
    )
    description: str | None = sif_field(
        spec=FieldSpec(wire="Description", scalar=Scalar.STRING, nillable=True)
    )


@dataclass(slots=True, kw_only=True, repr=False)
class LifeCycle(SifModel):
    """SIF ``LifeCycle``.

    This common metadata element describes the life cycle of the object it represents, based on
    the IEEE LOM LifeCycle element [LOM].

    Attributes:
        created: When the object was created by whom. This is a more persistent creation date
            than the date/time in the object's
        modification_history: An ordered set of
        time_elements: List of Time Elements.
    """

    created: Created | None = sif_field(
        spec=FieldSpec(wire="Created", model=Created, nillable=True)
    )
    modification_history: list[Modified] | None = sif_field(
        spec=FieldSpec(wire="ModificationHistory", model=Modified, item="Modified", nillable=True)
    )
    time_elements: list[TimeElement] | None = sif_field(
        spec=FieldSpec(wire="TimeElements", model=TimeElement, item="TimeElement", nillable=True)
    )


@dataclass(slots=True, kw_only=True, repr=False)
class SifMetadata(SifModel):
    """SIF ``SifMetadata``.

    A commonly defined container for metadata elements defined within SIF.

    Attributes:
        time_elements: SIF ``TimeElements``.
        life_cycle: This common metadata element describes the life cycle of the object it
            represents, based on the IEEE LOM LifeCycle element [LOM]
        e_tag: Used to manage versioning of object under race conditions (multiple clients
            posting versions of the same object)
    """

    time_elements: list[TimeElement] | None = sif_field(
        spec=FieldSpec(wire="TimeElements", model=TimeElement, item="TimeElement", nillable=True)
    )
    life_cycle: LifeCycle | None = sif_field(
        spec=FieldSpec(wire="LifeCycle", model=LifeCycle, nillable=True)
    )
    e_tag: str | None = sif_field(spec=FieldSpec(wire="ETag", scalar=Scalar.TOKEN, nillable=True))


@dataclass(slots=True, kw_only=True, repr=False)
class SifExtendedElement(SifModel):
    """SIF ``SifExtendedElement``.

    A name/value pair, the name being contained in the Name attribute, the value being the
    element content.

    Attributes:
        name: The name of the extended element. As it is possible that names for extended
            elements may collide from agent to agent, it is recommended that the names of
            extended elements be configurable in an agent, or that agents use URIs for the names
            of extended elements.
        sif_action: In a Change event, this flag can be used to indicate an element has been
            deleted from the parent list container. At a minimum the key for the list must also
            be present.
        content: The inner XML, with its own namespace declarations.
    """

    name: str | None = sif_field(
        spec=FieldSpec(
            wire="Name", scalar=Scalar.NORMALIZED_STRING, kind=Kind.ATTRIBUTE, required=True
        )
    )
    sif_action: codes.SifExtendedElementSifAction | str | None = sif_field(
        spec=FieldSpec(
            wire="SIF_Action",
            scalar=Scalar.TOKEN,
            code=codes.SifExtendedElementSifAction,
            kind=Kind.ATTRIBUTE,
        )
    )
    content: str | None = sif_field(spec=FieldSpec(wire="", scalar=Scalar.STRING, kind=Kind.MIXED))


@dataclass(slots=True, kw_only=True, repr=False)
class StudentEntryContainer(SifModel):
    """SIF ``StudentEntryContainer``.

    Container elements for EntryType information

    Attributes:
        code: Code indicating the type of entry for this enrollment
        other_code_list: List of other codes or strings that crosswalk to or serve as
            translations of the Code element paired with this common element. If Code changes
            and OtherCodes are supported, both Code and all associated OtherCode elements must
            be present.
    """

    code: codes.EntryType | str | None = sif_field(
        spec=FieldSpec(wire="Code", scalar=Scalar.TOKEN, code=codes.EntryType, required=True)
    )
    other_code_list: list[OtherCode] | None = sif_field(
        spec=FieldSpec(
            wire="OtherCodeList",
            model=OtherCode,
            item="OtherCode",
            items_required=True,
            nillable=True,
        )
    )


@dataclass(slots=True, kw_only=True, repr=False)
class Homeroom(SifModel):
    """SIF ``Homeroom``.

    Homeroom for this enrollment.

    Attributes:
        sif_ref_object: The name of the object referenced.
        value: The text of the element.
    """

    sif_ref_object: codes.HomeroomSifRefObject | str | None = sif_field(
        spec=FieldSpec(
            wire="SIF_RefObject",
            scalar=Scalar.TOKEN,
            code=codes.HomeroomSifRefObject,
            kind=Kind.ATTRIBUTE,
            required=True,
        )
    )
    value: str | None = sif_field(
        spec=FieldSpec(
            wire="",
            scalar=Scalar.TOKEN,
            pattern="[a-fA-F0-9]{8}-[a-fA-F0-9]{4}-[a-fA-F0-9]{4}-[a-fA-F0-9]{4}-[a-fA-F0-9]{12}",
            kind=Kind.TEXT,
            required=True,
        )
    )


@dataclass(slots=True, kw_only=True, repr=False)
class StaffRefId(SifModel):
    """SIF ``StaffRefId``.

    Staff member assigned as an advisor.

    Attributes:
        sif_ref_object: The name of the object referenced.
        value: The text of the element.
    """

    sif_ref_object: codes.StaffRefIdSifRefObject | str | None = sif_field(
        spec=FieldSpec(
            wire="SIF_RefObject",
            scalar=Scalar.TOKEN,
            code=codes.StaffRefIdSifRefObject,
            kind=Kind.ATTRIBUTE,
            required=True,
        )
    )
    value: str | None = sif_field(
        spec=FieldSpec(
            wire="",
            scalar=Scalar.TOKEN,
            pattern="[a-fA-F0-9]{8}-[a-fA-F0-9]{4}-[a-fA-F0-9]{4}-[a-fA-F0-9]{4}-[a-fA-F0-9]{12}",
            kind=Kind.TEXT,
            required=True,
        )
    )


@dataclass(slots=True, kw_only=True, repr=False)
class StudentExitStatusContainer(SifModel):
    """SIF ``StudentExitStatusContainer``.

    Container element for exit status codes.

    Attributes:
        code: Code indicating the closure status for this enrollment.
        other_code_list: List of other codes or strings that crosswalk to or serve as
            translations of the Code element paired with this common element. If Code changes
            and OtherCodes are supported, both Code and all associated OtherCode elements must
            be present.
    """

    code: codes.ExitWithdrawalStatus | str | None = sif_field(
        spec=FieldSpec(
            wire="Code", scalar=Scalar.TOKEN, code=codes.ExitWithdrawalStatus, required=True
        )
    )
    other_code_list: list[OtherCode] | None = sif_field(
        spec=FieldSpec(
            wire="OtherCodeList",
            model=OtherCode,
            item="OtherCode",
            items_required=True,
            nillable=True,
        )
    )


@dataclass(slots=True, kw_only=True, repr=False)
class StudentExitContainer(SifModel):
    """SIF ``StudentExitContainer``.

    Attributes:
        code: Code indicating the type of exit for this enrollment.
        other_code_list: List of other codes or strings that crosswalk to or serve as
            translations of the Code element paired with this common element. If Code changes
            and OtherCodes are supported, both Code and all associated OtherCode elements must
            be present.
    """

    code: codes.ExitWithdrawalType | str | None = sif_field(
        spec=FieldSpec(
            wire="Code", scalar=Scalar.TOKEN, code=codes.ExitWithdrawalType, required=True
        )
    )
    other_code_list: list[OtherCode] | None = sif_field(
        spec=FieldSpec(
            wire="OtherCodeList",
            model=OtherCode,
            item="OtherCode",
            items_required=True,
            nillable=True,
        )
    )


@dataclass(slots=True, kw_only=True, repr=False)
class CatchmentStatusContainer(SifModel):
    """SIF ``CatchmentStatusContainer``.

    Container element for location of an individual's legal residence relative to (within or
    outside) the boundaries of the school for this enrolment. Enrolment Catchment Status.

    Attributes:
        code: Code indicating the residency status for this enrollment. Code indicating
            Enrollment Catchment Status.
        other_code_list: List of other codes or strings that crosswalk to or serve as
            translations of the Code element paired with this common element. If Code changes
            and OtherCodes are supported, both Code and all associated OtherCode elements must
            be present.
    """

    code: codes.PublicSchoolCatchmentStatus | str | None = sif_field(
        spec=FieldSpec(
            wire="Code", scalar=Scalar.TOKEN, code=codes.PublicSchoolCatchmentStatus, required=True
        )
    )
    other_code_list: list[OtherCode] | None = sif_field(
        spec=FieldSpec(
            wire="OtherCodeList",
            model=OtherCode,
            item="OtherCode",
            items_required=True,
            nillable=True,
        )
    )


@dataclass(slots=True, kw_only=True, repr=False)
class PromotionInfo(SifModel):
    """SIF ``PromotionInfo``.

    Information on a student's promotion, retention, or demotion related to this enrollment
    instance.

    Attributes:
        promotion_status: This value should be set if this enrollment instance is closed for an
            end-of-year closeout or a mid-year promotion or demotion. A value other than NA
            should be specified when the enrollment instance represents an end-of-year closeout
            or mid-year promotion/demotion.
    """

    promotion_status: codes.PromotionInfoPromotionStatus | str | None = sif_field(
        spec=FieldSpec(
            wire="PromotionStatus",
            scalar=Scalar.TOKEN,
            code=codes.PromotionInfoPromotionStatus,
            nillable=True,
        )
    )


@dataclass(slots=True, kw_only=True, repr=False)
class SubjectArea(SifModel):
    """SIF ``SubjectArea``.

    Subject matter.

    Attributes:
        code: The subject area details
        other_code_list: SIF ``OtherCodeList``.
    """

    code: str | None = sif_field(
        spec=FieldSpec(wire="Code", scalar=Scalar.NORMALIZED_STRING, required=True)
    )
    other_code_list: list[OtherCode] | None = sif_field(
        spec=FieldSpec(
            wire="OtherCodeList",
            model=OtherCode,
            item="OtherCode",
            items_required=True,
            nillable=True,
        )
    )


@dataclass(slots=True, kw_only=True, repr=False)
class StudentSubjectChoice(SifModel):
    """SIF ``StudentSubjectChoice``.

    Subjects Students Choose

    Attributes:
        preference_number: Subject Priority
        subject_local_id: Local Subject Id
        study_description: Description about Study Mode.
        other_school_local_id: Local Id of a school where the student studies this subject if
            not at the home school.
    """

    preference_number: int | None = sif_field(
        spec=FieldSpec(wire="PreferenceNumber", scalar=Scalar.UNSIGNED_INT, nillable=True)
    )
    subject_local_id: str | None = sif_field(
        spec=FieldSpec(wire="SubjectLocalId", scalar=Scalar.NORMALIZED_STRING, required=True)
    )
    study_description: SubjectArea | None = sif_field(
        spec=FieldSpec(wire="StudyDescription", model=SubjectArea, nillable=True)
    )
    other_school_local_id: str | None = sif_field(
        spec=FieldSpec(wire="OtherSchoolLocalId", scalar=Scalar.NORMALIZED_STRING, nillable=True)
    )


@dataclass(slots=True, kw_only=True, repr=False)
class StudentGroup(SifModel):
    """SIF ``StudentGroup``.

    A particular grouping of students used locally.

    Attributes:
        group_category: The category or type of group being described. Code set driven so
            permissions can increase as required.
        group_local_id: LocalId of the Group.
        group_description: Local Description of the Group.
    """

    group_category: codes.GroupCategoryCode | str | None = sif_field(
        spec=FieldSpec(
            wire="GroupCategory", scalar=Scalar.TOKEN, code=codes.GroupCategoryCode, required=True
        )
    )
    group_local_id: str | None = sif_field(
        spec=FieldSpec(wire="GroupLocalId", scalar=Scalar.NORMALIZED_STRING, required=True)
    )
    group_description: str | None = sif_field(
        spec=FieldSpec(wire="GroupDescription", scalar=Scalar.NORMALIZED_STRING, nillable=True)
    )


@dataclass(slots=True, kw_only=True, repr=False)
class PublishingPermission(SifModel):
    """SIF ``PublishingPermission``.

    .

    Attributes:
        permission_category: What is the category of the permission is? Code set driven so
            permissions can increase as required.
        permission_value: Actual value of the Permission.
    """

    permission_category: codes.PermissionCategoryCode | str | None = sif_field(
        spec=FieldSpec(
            wire="PermissionCategory",
            scalar=Scalar.TOKEN,
            code=codes.PermissionCategoryCode,
            required=True,
        )
    )
    permission_value: codes.YesOrNoCategory | str | None = sif_field(
        spec=FieldSpec(
            wire="PermissionValue", scalar=Scalar.TOKEN, code=codes.YesOrNoCategory, required=True
        )
    )


@dataclass(slots=True, kw_only=True, repr=False)
class SchoolTravel(SifModel):
    """SIF ``SchoolTravel``.

    Information on how a student travels to or from school.

    Attributes:
        travel_mode: Mode of travel used
        travel_details: Further information on travel
        travel_accompaniment: Status of student's accompaniment
    """

    travel_mode: codes.TravelMode | str | None = sif_field(
        spec=FieldSpec(wire="TravelMode", scalar=Scalar.TOKEN, code=codes.TravelMode, nillable=True)
    )
    travel_details: str | None = sif_field(
        spec=FieldSpec(wire="TravelDetails", scalar=Scalar.NORMALIZED_STRING, nillable=True)
    )
    travel_accompaniment: codes.Accompaniment | str | None = sif_field(
        spec=FieldSpec(
            wire="TravelAccompaniment", scalar=Scalar.TOKEN, code=codes.Accompaniment, nillable=True
        )
    )


@dataclass(slots=True, kw_only=True, repr=False)
class TravelDetailsContainer(SifModel):
    """SIF ``TravelDetailsContainer``.

    Container for elements information on how a student travels to and from school.

    Attributes:
        to_school: Details on how a student travels to School
        from_school: Details on how a student travels from School
    """

    to_school: SchoolTravel | None = sif_field(
        spec=FieldSpec(wire="ToSchool", model=SchoolTravel, nillable=True)
    )
    from_school: SchoolTravel | None = sif_field(
        spec=FieldSpec(wire="FromSchool", model=SchoolTravel, nillable=True)
    )


@dataclass(slots=True, kw_only=True, repr=False)
class WorkingWithChildrenCheck(SifModel):
    """SIF ``WorkingWithChildrenCheck``.

    Evidence that an individual has been checked formally as authorised to work with children.

    Attributes:
        state_territory: State or territory that has performed the check.
        number: Number assigned the individual for the check.
        holder_name: Name of the individual as registered by the agency performing the check.
        type: Type of check performed for the individual.
        reasons: Rationale associated with the determination made by the agency performing the
            check.
        determination: Determination made by the agency.
        check_date: Date on which the check was performed.
        determination_date: Date on which the determination (clearance or rejection) was issued.
        expiry_date: Expiry date for the check.
    """

    state_territory: codes.StateTerritoryCode | str | None = sif_field(
        spec=FieldSpec(
            wire="StateTerritory",
            scalar=Scalar.TOKEN,
            code=codes.StateTerritoryCode,
            open_code=True,
            required=True,
        )
    )
    number: str | None = sif_field(
        spec=FieldSpec(wire="Number", scalar=Scalar.NORMALIZED_STRING, required=True)
    )
    holder_name: str | None = sif_field(
        spec=FieldSpec(wire="HolderName", scalar=Scalar.NORMALIZED_STRING, nillable=True)
    )
    type: str | None = sif_field(
        spec=FieldSpec(wire="Type", scalar=Scalar.NORMALIZED_STRING, nillable=True)
    )
    reasons: str | None = sif_field(
        spec=FieldSpec(wire="Reasons", scalar=Scalar.NORMALIZED_STRING, nillable=True)
    )
    determination: str | None = sif_field(
        spec=FieldSpec(wire="Determination", scalar=Scalar.NORMALIZED_STRING, nillable=True)
    )
    check_date: dt.date | None = sif_field(
        spec=FieldSpec(wire="CheckDate", scalar=Scalar.DATE, nillable=True)
    )
    determination_date: dt.date | None = sif_field(
        spec=FieldSpec(wire="DeterminationDate", scalar=Scalar.DATE, nillable=True)
    )
    expiry_date: dt.date | None = sif_field(
        spec=FieldSpec(wire="ExpiryDate", scalar=Scalar.DATE, nillable=True)
    )


@dataclass(slots=True, kw_only=True, repr=False)
class Relationship(SifModel):
    """SIF ``Relationship``.

    Code that defines the relationship of one person to another.

    Attributes:
        code: Code representing the relationship.
        other_code_list: List of other codes or strings that crosswalk to or serve as
            translations of the Code element paired with this common element. If Code changes
            and OtherCodes are supported, both Code and all associated OtherCode elements must
            be present.
    """

    code: codes.RelationshipToStudent | str | None = sif_field(
        spec=FieldSpec(
            wire="Code", scalar=Scalar.TOKEN, code=codes.RelationshipToStudent, required=True
        )
    )
    other_code_list: list[OtherCode] | None = sif_field(
        spec=FieldSpec(
            wire="OtherCodeList",
            model=OtherCode,
            item="OtherCode",
            items_required=True,
            nillable=True,
        )
    )


@dataclass(slots=True, kw_only=True, repr=False)
class ContactFlags(SifModel):
    """SIF ``ContactFlags``.

    Contains Yes/No characteristics of the contact person's role. Provide a Yes value for all
    that apply. At least one of the child elements of ContactFlags must have a Yes value. Do not
    publish the StudentContactRelationship instance if one of the child elements does not have a
    Yes value.

    Attributes:
        parent_legal_guardian: Does the individual have parental or legal guardianship
            responsibility for the student?
        pickup_rights: This element tells whether or not the contact has pickup rights.
        lives_with: Does the student live with this contact?
        access_to_records: Does this contact have access to the student's records?
        receives_assessment_report: In particular, should this contact receive a copy of the
            student report?
        emergency_contact: Should this contact be notified in case of emergency?
        has_custody: Does this contact have or share custody of the student?
        disciplinary_contact: Is this person to be contacted in case of disciplinary action?
        attendance_contact: Should this contact be notified in case of an attendance issue?
        primary_care_provider: Does this person provide daily living or personal assistance to
            the student?
        fees_billing: Is this the contact responsible for Payment of Fees?
        fees_access: Does this contact have access to fees information?
        family_mail: Does this person receive family mail?
        intervention_order: Is there an Intervention Order against this Contact?
    """

    parent_legal_guardian: codes.YesOrNoCategory | str | None = sif_field(
        spec=FieldSpec(
            wire="ParentLegalGuardian",
            scalar=Scalar.TOKEN,
            code=codes.YesOrNoCategory,
            nillable=True,
        )
    )
    pickup_rights: codes.YesOrNoCategory | str | None = sif_field(
        spec=FieldSpec(
            wire="PickupRights", scalar=Scalar.TOKEN, code=codes.YesOrNoCategory, nillable=True
        )
    )
    lives_with: codes.YesOrNoCategory | str | None = sif_field(
        spec=FieldSpec(
            wire="LivesWith", scalar=Scalar.TOKEN, code=codes.YesOrNoCategory, nillable=True
        )
    )
    access_to_records: codes.YesOrNoCategory | str | None = sif_field(
        spec=FieldSpec(
            wire="AccessToRecords", scalar=Scalar.TOKEN, code=codes.YesOrNoCategory, nillable=True
        )
    )
    receives_assessment_report: codes.YesOrNoCategory | str | None = sif_field(
        spec=FieldSpec(
            wire="ReceivesAssessmentReport",
            scalar=Scalar.TOKEN,
            code=codes.YesOrNoCategory,
            nillable=True,
        )
    )
    emergency_contact: codes.YesOrNoCategory | str | None = sif_field(
        spec=FieldSpec(
            wire="EmergencyContact", scalar=Scalar.TOKEN, code=codes.YesOrNoCategory, nillable=True
        )
    )
    has_custody: codes.YesOrNoCategory | str | None = sif_field(
        spec=FieldSpec(
            wire="HasCustody", scalar=Scalar.TOKEN, code=codes.YesOrNoCategory, nillable=True
        )
    )
    disciplinary_contact: codes.YesOrNoCategory | str | None = sif_field(
        spec=FieldSpec(
            wire="DisciplinaryContact",
            scalar=Scalar.TOKEN,
            code=codes.YesOrNoCategory,
            nillable=True,
        )
    )
    attendance_contact: codes.YesOrNoCategory | str | None = sif_field(
        spec=FieldSpec(
            wire="AttendanceContact", scalar=Scalar.TOKEN, code=codes.YesOrNoCategory, nillable=True
        )
    )
    primary_care_provider: codes.YesOrNoCategory | str | None = sif_field(
        spec=FieldSpec(
            wire="PrimaryCareProvider",
            scalar=Scalar.TOKEN,
            code=codes.YesOrNoCategory,
            nillable=True,
        )
    )
    fees_billing: codes.YesOrNoCategory | str | None = sif_field(
        spec=FieldSpec(
            wire="FeesBilling", scalar=Scalar.TOKEN, code=codes.YesOrNoCategory, nillable=True
        )
    )
    fees_access: codes.YesOrNoCategory | str | None = sif_field(
        spec=FieldSpec(
            wire="FeesAccess", scalar=Scalar.TOKEN, code=codes.YesOrNoCategory, nillable=True
        )
    )
    family_mail: codes.YesOrNoCategory | str | None = sif_field(
        spec=FieldSpec(
            wire="FamilyMail", scalar=Scalar.TOKEN, code=codes.YesOrNoCategory, nillable=True
        )
    )
    intervention_order: codes.YesOrNoCategory | str | None = sif_field(
        spec=FieldSpec(
            wire="InterventionOrder", scalar=Scalar.TOKEN, code=codes.YesOrNoCategory, nillable=True
        )
    )


@dataclass(slots=True, kw_only=True, repr=False)
class StudentContactFeePercentage(SifModel):
    """SIF ``StudentContactFeePercentage``.

    Percentage of school fees paid by a student contact for a student.

    Attributes:
        curriculum: Percentage of curriculum-related school fees paid by a student contact for a
            student.
        other: Percentage of other school fees paid by a student contact for a student.
    """

    curriculum: Decimal | None = sif_field(
        spec=FieldSpec(
            wire="Curriculum", scalar=Scalar.DECIMAL, minimum=0, maximum=100, nillable=True
        )
    )
    other: Decimal | None = sif_field(
        spec=FieldSpec(wire="Other", scalar=Scalar.DECIMAL, minimum=0, maximum=100, nillable=True)
    )


@dataclass(slots=True, kw_only=True, repr=False)
class PrincipalInfo(SifModel):
    """SIF ``PrincipalInfo``.

    Information about the campus or school principal.

    Attributes:
        contact_name: The name of the principal.
        contact_title: The principal's title.
        phone_number_list: The principal's phone number(s).
        email_list: The principal's e-mail address(es).
    """

    contact_name: NameOfRecord | None = sif_field(
        spec=FieldSpec(wire="ContactName", model=NameOfRecord, required=True)
    )
    contact_title: str | None = sif_field(
        spec=FieldSpec(wire="ContactTitle", scalar=Scalar.NORMALIZED_STRING, nillable=True)
    )
    phone_number_list: list[PhoneNumber] | None = sif_field(
        spec=FieldSpec(
            wire="PhoneNumberList",
            model=PhoneNumber,
            item="PhoneNumber",
            items_required=True,
            nillable=True,
        )
    )
    email_list: list[Email] | None = sif_field(
        spec=FieldSpec(
            wire="EmailList", model=Email, item="Email", items_required=True, nillable=True
        )
    )


@dataclass(slots=True, kw_only=True, repr=False)
class Name(SifModel):
    """SIF ``Name``.

    The Name element, which could belong to a student, staff member, contact, etc. This element
    or a form of this element with a subset of Type values occurs within objects such as
    StudentPersonal, StudentContactPersonal, StaffPersonal, etc.

    Attributes:
        type: Code that specifies what type of name this is. If unsure, use LGL.
        title: A title or prefix associated with the name. If any of: Mr, Mrs, Ms, Miss, Rev,
            Fr, Dr, Prof, Hon, Sir, Lord, Lady - these must be as shown, otherwise free text.
            Note that title is not applicable to learners.
        family_name: Family name. That part of the person's name which is used to describe
            family, clan, tribal group, or marital association. Note that this element is
            required when known. However, it may not be possible to know the family name in
            which case you should add the available information to the FullName element.
        given_name: Given name of the person. Note that this element is required if known.
            However, it may not be possible to know the given name in which case you should add
            the available information to the FullName element.
        middle_name: All other given or middle names, each separated with a single space
            character.
        family_name_first: An indicator used to identify the naming conventions used by some
            predominantly non-European, ethnic or language groups and related to the display
            nature of a name.
        preferred_family_name: The family name preferred most by the person (as written).
        preferred_family_name_first: An indicator used to identify the naming conventions used
            by some predominantly non-European, ethnic or language groups and related to the
            display nature of a name.
        preferred_given_name: The given name preferred most by the person (as written).
        suffix: Textual suffix like PHD, JP, BSc.
        full_name: A free text field for the complete name for display purposes. If this is
            associated with a StudentPersonal,StaffPersonal or StudentContactPersonal record and
            the FamilyName and GivenName are not both specified, then this becomes mandatory.
    """

    type: codes.NameUsageType | str | None = sif_field(
        spec=FieldSpec(
            wire="Type",
            scalar=Scalar.TOKEN,
            code=codes.NameUsageType,
            kind=Kind.ATTRIBUTE,
            required=True,
        )
    )
    title: str | None = sif_field(
        spec=FieldSpec(wire="Title", scalar=Scalar.NORMALIZED_STRING, nillable=True)
    )
    family_name: str | None = sif_field(
        spec=FieldSpec(wire="FamilyName", scalar=Scalar.NORMALIZED_STRING, nillable=True)
    )
    given_name: str | None = sif_field(
        spec=FieldSpec(wire="GivenName", scalar=Scalar.NORMALIZED_STRING, nillable=True)
    )
    middle_name: str | None = sif_field(
        spec=FieldSpec(wire="MiddleName", scalar=Scalar.NORMALIZED_STRING, nillable=True)
    )
    family_name_first: codes.YesOrNoCategory | str | None = sif_field(
        spec=FieldSpec(
            wire="FamilyNameFirst", scalar=Scalar.TOKEN, code=codes.YesOrNoCategory, nillable=True
        )
    )
    preferred_family_name: str | None = sif_field(
        spec=FieldSpec(wire="PreferredFamilyName", scalar=Scalar.NORMALIZED_STRING, nillable=True)
    )
    preferred_family_name_first: codes.YesOrNoCategory | str | None = sif_field(
        spec=FieldSpec(
            wire="PreferredFamilyNameFirst",
            scalar=Scalar.TOKEN,
            code=codes.YesOrNoCategory,
            nillable=True,
        )
    )
    preferred_given_name: str | None = sif_field(
        spec=FieldSpec(wire="PreferredGivenName", scalar=Scalar.NORMALIZED_STRING, nillable=True)
    )
    suffix: str | None = sif_field(
        spec=FieldSpec(wire="Suffix", scalar=Scalar.NORMALIZED_STRING, nillable=True)
    )
    full_name: str | None = sif_field(
        spec=FieldSpec(wire="FullName", scalar=Scalar.NORMALIZED_STRING, nillable=True)
    )


@dataclass(slots=True, kw_only=True, repr=False)
class ContactInfo(SifModel):
    """SIF ``ContactInfo``.

    Common element used to supply information for a contact person at a school, LEA, or other
    institution.

    Attributes:
        name: SIF ``Name``.
        position_title: The contact person's position title.
        role: Role played by this contact in this instance.
        registration_details: Registration Details of the Contact.
        qualifications: Qualifications of the Contact.
        address: Address of the contact.
        email_list: List of Email elements.
        phone_number_list: List of PhoneNumber elements.
    """

    name: Name | None = sif_field(spec=FieldSpec(wire="Name", model=Name, required=True))
    position_title: str | None = sif_field(
        spec=FieldSpec(wire="PositionTitle", scalar=Scalar.NORMALIZED_STRING, nillable=True)
    )
    role: str | None = sif_field(
        spec=FieldSpec(wire="Role", scalar=Scalar.NORMALIZED_STRING, nillable=True)
    )
    registration_details: str | None = sif_field(
        spec=FieldSpec(wire="RegistrationDetails", scalar=Scalar.NORMALIZED_STRING, nillable=True)
    )
    qualifications: str | None = sif_field(
        spec=FieldSpec(wire="Qualifications", scalar=Scalar.NORMALIZED_STRING, nillable=True)
    )
    address: Address | None = sif_field(
        spec=FieldSpec(wire="Address", model=Address, nillable=True)
    )
    email_list: list[Email] | None = sif_field(
        spec=FieldSpec(
            wire="EmailList", model=Email, item="Email", items_required=True, nillable=True
        )
    )
    phone_number_list: list[PhoneNumber] | None = sif_field(
        spec=FieldSpec(
            wire="PhoneNumberList",
            model=PhoneNumber,
            item="PhoneNumber",
            items_required=True,
            nillable=True,
        )
    )


@dataclass(slots=True, kw_only=True, repr=False)
class SchoolContact(SifModel):
    """SIF ``SchoolContact``.

    Information on contact persons for this school.

    Attributes:
        publish_in_directory: Indicates whether or not this school contact's information should
            be published in a directory of school information.
        contact_info: Common element used to supply information for a contact person at a
            school, LEA, or other institution.
    """

    publish_in_directory: codes.YesOrNoCategory | str | None = sif_field(
        spec=FieldSpec(
            wire="PublishInDirectory",
            scalar=Scalar.TOKEN,
            code=codes.YesOrNoCategory,
            nillable=True,
        )
    )
    contact_info: ContactInfo | None = sif_field(
        spec=FieldSpec(wire="ContactInfo", model=ContactInfo, required=True)
    )


@dataclass(slots=True, kw_only=True, repr=False)
class CampusContainer(SifModel):
    """SIF ``CampusContainer``.

    Optional campus details.

    Attributes:
        parent_school_id: Parent School Id needs to be supplied if this Campus is not the Admin
            Campus. This number should be the state-assigned identifier for this school or the
            locally-assigned identifier for this school.
        parent_school_ref_id: Parent School RefId may be supplied if this Campus is not the
            Admin Campus.
        school_campus_id: Specific Campus Id - This may be the same as the School Local Id.
        campus_type: Type of campus.
        admin_status: Is this campus the Admin Campus?
    """

    parent_school_id: str | None = sif_field(
        spec=FieldSpec(wire="ParentSchoolId", scalar=Scalar.NORMALIZED_STRING, nillable=True)
    )
    parent_school_ref_id: str | None = sif_field(
        spec=FieldSpec(
            wire="ParentSchoolRefId",
            scalar=Scalar.TOKEN,
            pattern="[a-fA-F0-9]{8}-[a-fA-F0-9]{4}-[a-fA-F0-9]{4}-[a-fA-F0-9]{4}-[a-fA-F0-9]{12}",
            nillable=True,
        )
    )
    school_campus_id: str | None = sif_field(
        spec=FieldSpec(wire="SchoolCampusId", scalar=Scalar.NORMALIZED_STRING, required=True)
    )
    campus_type: codes.SchoolLevel | str | None = sif_field(
        spec=FieldSpec(
            wire="CampusType", scalar=Scalar.TOKEN, code=codes.SchoolLevel, nillable=True
        )
    )
    admin_status: codes.YesOrNoCategory | str | None = sif_field(
        spec=FieldSpec(
            wire="AdminStatus", scalar=Scalar.TOKEN, code=codes.YesOrNoCategory, required=True
        )
    )


@dataclass(slots=True, kw_only=True, repr=False)
class YearLevelEnrollment(SifModel):
    """SIF ``YearLevelEnrollment``.

    Container for Year Level of Enrolments.

    Attributes:
        year: Year level for which students are counted.
        enrollment: Number of students enrolled in the year level.
    """

    year: codes.YearLevelCode | str | None = sif_field(
        spec=FieldSpec(wire="Year", scalar=Scalar.TOKEN, code=codes.YearLevelCode, required=True)
    )
    enrollment: str | None = sif_field(
        spec=FieldSpec(wire="Enrollment", scalar=Scalar.NORMALIZED_STRING, required=True)
    )


@dataclass(slots=True, kw_only=True, repr=False)
class TotalEnrollments(SifModel):
    """SIF ``TotalEnrollments``.

    Optional School/Campus enrolments.

    Attributes:
        girls: Number of enrolled Female students.
        boys: Number of enrolled Male students.
        total_students: Total number of enrolled students.
    """

    girls: str | None = sif_field(
        spec=FieldSpec(wire="Girls", scalar=Scalar.NORMALIZED_STRING, nillable=True)
    )
    boys: str | None = sif_field(
        spec=FieldSpec(wire="Boys", scalar=Scalar.NORMALIZED_STRING, nillable=True)
    )
    total_students: str | None = sif_field(
        spec=FieldSpec(wire="TotalStudents", scalar=Scalar.NORMALIZED_STRING, nillable=True)
    )


@dataclass(slots=True, kw_only=True, repr=False)
class Agency(SifModel):
    """SIF ``Agency``.

    The classification of the education agency within the geographic boundaries of a state
    according to the level of administrative and operational control.

    Attributes:
        code: Code indicating the operational/administrative level.
        other_code_list: SIF ``OtherCodeList``.
    """

    code: codes.EducationAgencyType | str | None = sif_field(
        spec=FieldSpec(
            wire="Code", scalar=Scalar.TOKEN, code=codes.EducationAgencyType, required=True
        )
    )
    other_code_list: list[OtherCode] | None = sif_field(
        spec=FieldSpec(
            wire="OtherCodeList",
            model=OtherCode,
            item="OtherCode",
            items_required=True,
            nillable=True,
        )
    )


@dataclass(slots=True, kw_only=True, repr=False)
class LEAContact(SifModel):
    """SIF ``LEAContact``.

    Information on contact persons for this LEA.

    Attributes:
        publish_in_directory: Indicates whether or not this LEA contact's information should be
            published in a directory of LEA information.
        contact_info: Common element used to supply information for a contact person at a
            school, LEA, or other institution..
    """

    publish_in_directory: codes.YesOrNoCategory | str | None = sif_field(
        spec=FieldSpec(
            wire="PublishInDirectory",
            scalar=Scalar.TOKEN,
            code=codes.YesOrNoCategory,
            nillable=True,
        )
    )
    contact_info: ContactInfo | None = sif_field(
        spec=FieldSpec(wire="ContactInfo", model=ContactInfo, required=True)
    )


@dataclass(slots=True, kw_only=True, repr=False)
class StaffMostRecentContainer(SifModel):
    """SIF ``StaffMostRecentContainer``.

    Container for elements reflecting the most recent assignment of a staff member. If the staff
    member is currently assigned, the elements contain current information.

    Attributes:
        school_local_id: Local identifier representing the school in which the staff is or was
            most recently teaching in.
        school_acara_id: Identifier of the school in which the staff member is or was most
            recently assigned, as listed in the Australian School List.
        local_campus_id: Local identifier for a specific campus Id. This may be the same as the
            school local Id, but is expected to be supplied only if the school does in fact have
            distinct campuses.
        naplan_class_list: Container for a list of classes a teacher may be responsible for with
            regard to NAPLAN only.
        home_group: The current home group (if any) that the staff member is responsible for.
    """

    school_local_id: str | None = sif_field(
        spec=FieldSpec(wire="SchoolLocalId", scalar=Scalar.NORMALIZED_STRING, nillable=True)
    )
    school_acara_id: str | None = sif_field(
        spec=FieldSpec(wire="SchoolACARAId", scalar=Scalar.NORMALIZED_STRING, nillable=True)
    )
    local_campus_id: str | None = sif_field(
        spec=FieldSpec(wire="LocalCampusId", scalar=Scalar.NORMALIZED_STRING, nillable=True)
    )
    naplan_class_list: list[str] | None = sif_field(
        spec=FieldSpec(
            wire="NAPLANClassList", scalar=Scalar.NORMALIZED_STRING, item="ClassCode", nillable=True
        )
    )
    home_group: str | None = sif_field(
        spec=FieldSpec(wire="HomeGroup", scalar=Scalar.NORMALIZED_STRING, nillable=True)
    )


@dataclass(slots=True, kw_only=True, repr=False)
class StaffSubject(SifModel):
    """SIF ``StaffSubject``.

    This element contains Staff subjects they are eligible to teach together with the teaching
    preference.

    Attributes:
        preference_number: Priority of Subject to Teach.
        subject_local_id: Local Subject Id
        time_table_subject_ref_id: RefId of TimeTableSubject
    """

    preference_number: int | None = sif_field(
        spec=FieldSpec(wire="PreferenceNumber", scalar=Scalar.UNSIGNED_INT, required=True)
    )
    subject_local_id: str | None = sif_field(
        spec=FieldSpec(wire="SubjectLocalId", scalar=Scalar.NORMALIZED_STRING, nillable=True)
    )
    time_table_subject_ref_id: str | None = sif_field(
        spec=FieldSpec(
            wire="TimeTableSubjectRefId",
            scalar=Scalar.TOKEN,
            pattern="[a-fA-F0-9]{8}-[a-fA-F0-9]{4}-[a-fA-F0-9]{4}-[a-fA-F0-9]{4}-[a-fA-F0-9]{12}",
            nillable=True,
        )
    )


@dataclass(slots=True, kw_only=True, repr=False)
class StaffActivityExtension(SifModel):
    """SIF ``StaffActivityExtension``.

    The purpose of the Teacher's role as related to students. Equivalent to 'JobFunction' in US
    Object.

    Attributes:
        code: Code representing the type of staff activity undertaken.
        other_code_list: List of other codes or strings that crosswalk to or serve as
            translations of the Code element paired with this common element. If Code changes
            and OtherCodes are supported, both Code and all associated OtherCode elements must
            be present.
    """

    code: codes.StaffActivity | str | None = sif_field(
        spec=FieldSpec(wire="Code", scalar=Scalar.TOKEN, code=codes.StaffActivity, required=True)
    )
    other_code_list: list[OtherCode] | None = sif_field(
        spec=FieldSpec(
            wire="OtherCodeList",
            model=OtherCode,
            item="OtherCode",
            items_required=True,
            nillable=True,
        )
    )


@dataclass(slots=True, kw_only=True, repr=False)
class IdentityAssertion(SifModel):
    """SIF ``IdentityAssertion``.

    The identification string for this user.

    Attributes:
        schema_name: The name of the field.
        value: The text of the element.
    """

    schema_name: str | None = sif_field(
        spec=FieldSpec(
            wire="SchemaName", scalar=Scalar.NORMALIZED_STRING, kind=Kind.ATTRIBUTE, required=True
        )
    )
    value: str | None = sif_field(
        spec=FieldSpec(wire="", scalar=Scalar.NORMALIZED_STRING, kind=Kind.TEXT, required=True)
    )


@dataclass(slots=True, kw_only=True, repr=False)
class Password(SifModel):
    """SIF ``Password``.

    Attributes:
        algorithm: The method used to encrypt the user's password. See the implementation
            details below.
        key_name: The name of the key to be used for decryption of the password. Left blank for
            hash algorithms (MD5 and SHA1).
        value: The text of the element.
    """

    algorithm: codes.PasswordAlgorithm | str | None = sif_field(
        spec=FieldSpec(
            wire="Algorithm",
            scalar=Scalar.TOKEN,
            code=codes.PasswordAlgorithm,
            kind=Kind.ATTRIBUTE,
            required=True,
        )
    )
    key_name: str | None = sif_field(
        spec=FieldSpec(
            wire="KeyName", scalar=Scalar.NORMALIZED_STRING, kind=Kind.ATTRIBUTE, required=True
        )
    )
    value: bytes | None = sif_field(
        spec=FieldSpec(wire="", scalar=Scalar.BASE64, kind=Kind.TEXT, required=True)
    )


@dataclass(slots=True, kw_only=True, repr=False)
class PictureSource(SifModel):
    """SIF ``PictureSource``.

    This element defines the picture. If the Type attribute is URL, this is the location of the
    picture in [JPEG] format; if Type is JPEG, this is the [JPEG] image data encoded using the
    Base64 Content-Transfer-Encoding defined in Section 6.8 of [RFC 2045].

    Attributes:
        type: The way the picture is specified.
        value: The text of the element.
    """

    type: codes.PictureSource | str | None = sif_field(
        spec=FieldSpec(
            wire="Type",
            scalar=Scalar.TOKEN,
            code=codes.PictureSource,
            kind=Kind.ATTRIBUTE,
            required=True,
            privacy=Privacy.MEDIUM,
        )
    )
    value: str | None = sif_field(
        spec=FieldSpec(wire="", scalar=Scalar.TOKEN, kind=Kind.TEXT, required=True)
    )


@dataclass(slots=True, kw_only=True, repr=False)
class SettingLocation(SifModel):
    """SIF ``SettingLocation``.

    Attributes:
        setting_location_name: Name of the location.
        setting_location_type: SIF ``SettingLocationType``.
        setting_location_ref_id: RefId of the location object if the location is a SIF Object
            such as
        setting_location_object_type_name: Type of SIF Object
    """

    setting_location_name: str | None = sif_field(
        spec=FieldSpec(wire="SettingLocationName", scalar=Scalar.TOKEN, nillable=True)
    )
    setting_location_type: str | None = sif_field(
        spec=FieldSpec(wire="SettingLocationType", scalar=Scalar.TOKEN, nillable=True)
    )
    setting_location_ref_id: str | None = sif_field(
        spec=FieldSpec(
            wire="SettingLocationRefId",
            scalar=Scalar.TOKEN,
            pattern="[a-fA-F0-9]{8}-[a-fA-F0-9]{4}-[a-fA-F0-9]{4}-[a-fA-F0-9]{4}-[a-fA-F0-9]{12}",
            nillable=True,
        )
    )
    setting_location_object_type_name: str | None = sif_field(
        spec=FieldSpec(wire="SettingLocationObjectTypeName", scalar=Scalar.TOKEN, required=True)
    )


@dataclass(slots=True, kw_only=True, repr=False)
class ShareWith(SifModel):
    """SIF ``ShareWith``.

    Information about data sharing.

    Attributes:
        share_with_party: Who data could be shared with?
        share_with_ref_id: RefId of entity data to be shared with if known.
        share_with_object_type_name: The name of the object referenced.
        share_with_local_id: LocalId of entity data to be shared with if known.
        share_with_name: The name of the person/body. Only to be used when a SIF reference
            object not available.
        share_with_relationship: The relationship of the person/body. Only to be used when a SIF
            reference object not available.
        share_with_purpose: Why is this information to be shared?
        share_with_role: Role of the information to be shared?
        share_with_comments: Comments associated with Sharing arrangement
        permission_to_on_share: Can this information be shared with other parties?
        share_with_url: URL Associated with Share
    """

    share_with_party: str | None = sif_field(
        spec=FieldSpec(wire="ShareWithParty", scalar=Scalar.NORMALIZED_STRING, required=True)
    )
    share_with_ref_id: str | None = sif_field(
        spec=FieldSpec(
            wire="ShareWithRefId",
            scalar=Scalar.TOKEN,
            pattern="[a-fA-F0-9]{8}-[a-fA-F0-9]{4}-[a-fA-F0-9]{4}-[a-fA-F0-9]{4}-[a-fA-F0-9]{12}",
            nillable=True,
        )
    )
    share_with_object_type_name: str | None = sif_field(
        spec=FieldSpec(
            wire="ShareWithObjectTypeName", scalar=Scalar.NORMALIZED_STRING, nillable=True
        )
    )
    share_with_local_id: str | None = sif_field(
        spec=FieldSpec(wire="ShareWithLocalId", scalar=Scalar.NORMALIZED_STRING, nillable=True)
    )
    share_with_name: str | None = sif_field(
        spec=FieldSpec(wire="ShareWithName", scalar=Scalar.NORMALIZED_STRING, nillable=True)
    )
    share_with_relationship: str | None = sif_field(
        spec=FieldSpec(wire="ShareWithRelationship", scalar=Scalar.NORMALIZED_STRING, nillable=True)
    )
    share_with_purpose: str | None = sif_field(
        spec=FieldSpec(wire="ShareWithPurpose", scalar=Scalar.STRING, required=True)
    )
    share_with_role: str | None = sif_field(
        spec=FieldSpec(wire="ShareWithRole", scalar=Scalar.STRING, required=True)
    )
    share_with_comments: str | None = sif_field(
        spec=FieldSpec(wire="ShareWithComments", scalar=Scalar.STRING, nillable=True)
    )
    permission_to_on_share: codes.GenericYesNo | str | None = sif_field(
        spec=FieldSpec(
            wire="PermissionToOnShare", scalar=Scalar.TOKEN, code=codes.GenericYesNo, required=True
        )
    )
    share_with_url: str | None = sif_field(
        spec=FieldSpec(wire="ShareWithURL", scalar=Scalar.TOKEN, nillable=True)
    )


@dataclass(slots=True, kw_only=True, repr=False)
class DoNotShareWith(SifModel):
    """SIF ``DoNotShareWith``.

    Information about data sharing.

    Attributes:
        do_not_share_with_party: Who data should not be shared with? (Can we agree on a
            broadlist that can be typed for enumeration?)
        do_not_share_with_ref_id: RefId of entity date not to be shared with if known.
        do_not_share_with_object_type_name: The name of the object referenced.
        do_not_share_with_local_id: LocalId of entity data not to be shared with if known.
        do_not_share_with_name: The name of the person/body. Only to be used when a SIF
            reference object not available.
        do_not_share_with_relationship: The relationship of the person/body. Only to be used
            when a SIF reference object not available.
        do_not_share_with_purpose: Why is this information is not to be shared?
        do_not_share_with_role: Role of the information to be shared?
        do_not_share_with_comments: Comments associated with Sharing arrangement
        do_not_share_with_url: URL Associated with Share
    """

    do_not_share_with_party: str | None = sif_field(
        spec=FieldSpec(wire="DoNotShareWithParty", scalar=Scalar.NORMALIZED_STRING, required=True)
    )
    do_not_share_with_ref_id: str | None = sif_field(
        spec=FieldSpec(
            wire="DoNotShareWithRefId",
            scalar=Scalar.TOKEN,
            pattern="[a-fA-F0-9]{8}-[a-fA-F0-9]{4}-[a-fA-F0-9]{4}-[a-fA-F0-9]{4}-[a-fA-F0-9]{12}",
            nillable=True,
        )
    )
    do_not_share_with_object_type_name: str | None = sif_field(
        spec=FieldSpec(
            wire="DoNotShareWithObjectTypeName", scalar=Scalar.NORMALIZED_STRING, nillable=True
        )
    )
    do_not_share_with_local_id: str | None = sif_field(
        spec=FieldSpec(wire="DoNotShareWithLocalId", scalar=Scalar.NORMALIZED_STRING, nillable=True)
    )
    do_not_share_with_name: str | None = sif_field(
        spec=FieldSpec(wire="DoNotShareWithName", scalar=Scalar.NORMALIZED_STRING, nillable=True)
    )
    do_not_share_with_relationship: str | None = sif_field(
        spec=FieldSpec(
            wire="DoNotShareWithRelationship", scalar=Scalar.NORMALIZED_STRING, nillable=True
        )
    )
    do_not_share_with_purpose: str | None = sif_field(
        spec=FieldSpec(wire="DoNotShareWithPurpose", scalar=Scalar.STRING, required=True)
    )
    do_not_share_with_role: str | None = sif_field(
        spec=FieldSpec(wire="DoNotShareWithRole", scalar=Scalar.STRING, required=True)
    )
    do_not_share_with_comments: str | None = sif_field(
        spec=FieldSpec(wire="DoNotShareWithComments", scalar=Scalar.STRING, nillable=True)
    )
    do_not_share_with_url: str | None = sif_field(
        spec=FieldSpec(wire="DoNotShareWithURL", scalar=Scalar.TOKEN, nillable=True)
    )


@dataclass(slots=True, kw_only=True, repr=False)
class DataDomainObligation(SifModel):
    """SIF ``DataDomainObligation``.

    .

    Attributes:
        data_domain: SIF ``DataDomain``.
        domain_comments: Comments associated with data obligation.
        share_with_list: SIF ``ShareWithList``.
        do_not_share_with_list: SIF ``DoNotShareWithList``.
    """

    data_domain: str | None = sif_field(
        spec=FieldSpec(wire="DataDomain", scalar=Scalar.STRING, required=True)
    )
    domain_comments: str | None = sif_field(
        spec=FieldSpec(wire="DomainComments", scalar=Scalar.STRING, required=True)
    )
    share_with_list: list[ShareWith] | None = sif_field(
        spec=FieldSpec(wire="ShareWithList", model=ShareWith, item="ShareWith", nillable=True)
    )
    do_not_share_with_list: list[DoNotShareWith] | None = sif_field(
        spec=FieldSpec(
            wire="DoNotShareWithList", model=DoNotShareWith, item="DoNotShareWith", nillable=True
        )
    )


@dataclass(slots=True, kw_only=True, repr=False)
class NeverShareWith(SifModel):
    """SIF ``NeverShareWith``.

    Information about data sharing.

    Attributes:
        never_share_with_party: Who data should never be shared with?
        never_share_with_ref_id: RefId of entity never to be shared with if known.
        never_share_with_object_type_name: The name of the object referenced.
        never_share_with_local_id: LocalId of entity never to be shared with if known.
        never_share_with_name: The name of the person/body. Only to be used when a SIF reference
            object not available.
        never_share_with_relationship: The relationship of the person/body. Only to be used when
            a SIF reference object not available.
        never_share_with_purpose: Purpose of information never to be shared?
        never_share_with_role: Role of information never to be shared?
        never_share_with_comments: Comments associated with Sharing arrangement
        never_share_with_url: URL Associated with Share
    """

    never_share_with_party: str | None = sif_field(
        spec=FieldSpec(wire="NeverShareWithParty", scalar=Scalar.NORMALIZED_STRING, required=True)
    )
    never_share_with_ref_id: str | None = sif_field(
        spec=FieldSpec(
            wire="NeverShareWithRefId",
            scalar=Scalar.TOKEN,
            pattern="[a-fA-F0-9]{8}-[a-fA-F0-9]{4}-[a-fA-F0-9]{4}-[a-fA-F0-9]{4}-[a-fA-F0-9]{12}",
            nillable=True,
        )
    )
    never_share_with_object_type_name: str | None = sif_field(
        spec=FieldSpec(
            wire="NeverShareWithObjectTypeName", scalar=Scalar.NORMALIZED_STRING, nillable=True
        )
    )
    never_share_with_local_id: str | None = sif_field(
        spec=FieldSpec(wire="NeverShareWithLocalId", scalar=Scalar.NORMALIZED_STRING, nillable=True)
    )
    never_share_with_name: str | None = sif_field(
        spec=FieldSpec(wire="NeverShareWithName", scalar=Scalar.NORMALIZED_STRING, nillable=True)
    )
    never_share_with_relationship: str | None = sif_field(
        spec=FieldSpec(
            wire="NeverShareWithRelationship", scalar=Scalar.NORMALIZED_STRING, nillable=True
        )
    )
    never_share_with_purpose: str | None = sif_field(
        spec=FieldSpec(wire="NeverShareWithPurpose", scalar=Scalar.STRING, required=True)
    )
    never_share_with_role: str | None = sif_field(
        spec=FieldSpec(wire="NeverShareWithRole", scalar=Scalar.STRING, required=True)
    )
    never_share_with_comments: str | None = sif_field(
        spec=FieldSpec(wire="NeverShareWithComments", scalar=Scalar.STRING, nillable=True)
    )
    never_share_with_url: str | None = sif_field(
        spec=FieldSpec(wire="NeverShareWithURL", scalar=Scalar.TOKEN, nillable=True)
    )


@dataclass(slots=True, kw_only=True, repr=False)
class ConsentToSharingOfDataContainer(SifModel):
    """SIF ``ConsentToSharingOfDataContainer``.

    Container for sharing of data

    Attributes:
        data_domain_obligation_list: SIF ``DataDomainObligationList``.
        never_share_with_list: SIF ``NeverShareWithList``.
    """

    data_domain_obligation_list: list[DataDomainObligation] | None = sif_field(
        spec=FieldSpec(
            wire="DataDomainObligationList",
            model=DataDomainObligation,
            item="DataDomainObligation",
            nillable=True,
        )
    )
    never_share_with_list: list[NeverShareWith] | None = sif_field(
        spec=FieldSpec(
            wire="NeverShareWithList", model=NeverShareWith, item="NeverShareWith", nillable=True
        )
    )


@dataclass(slots=True, kw_only=True, repr=False)
class PermissionToParticipate(SifModel):
    """SIF ``PermissionToParticipate``.

    Attributes:
        permission_category: What is the category of permission
        permission: What is the Permission?
        permission_value: Permission or not?
        permission_start_date: Start Date Associated with Permission
        permission_end_date: End Date Associated with Permission
        permission_grantee_ref_id: RefId of the person granting permission if known.
        permission_grantee_object_type_name: The name of the object referenced.
        permission_grantee_name: The name of the person. Only to be used when a SIF reference
            object not available.
        permission_grantee_relationship: The relationship of the person. Only to be used when a
            SIF reference object not available.
        permission_comments: Comments Associated with Permission
    """

    permission_category: str | None = sif_field(
        spec=FieldSpec(wire="PermissionCategory", scalar=Scalar.NORMALIZED_STRING, required=True)
    )
    permission: str | None = sif_field(
        spec=FieldSpec(wire="Permission", scalar=Scalar.STRING, required=True)
    )
    permission_value: codes.PermissionToParticipatePermissionValue | str | None = sif_field(
        spec=FieldSpec(
            wire="PermissionValue",
            scalar=Scalar.TOKEN,
            code=codes.PermissionToParticipatePermissionValue,
            nillable=True,
        )
    )
    permission_start_date: dt.date | None = sif_field(
        spec=FieldSpec(wire="PermissionStartDate", scalar=Scalar.DATE, nillable=True)
    )
    permission_end_date: dt.date | None = sif_field(
        spec=FieldSpec(wire="PermissionEndDate", scalar=Scalar.DATE, nillable=True)
    )
    permission_grantee_ref_id: str | None = sif_field(
        spec=FieldSpec(
            wire="PermissionGranteeRefId",
            scalar=Scalar.TOKEN,
            pattern="[a-fA-F0-9]{8}-[a-fA-F0-9]{4}-[a-fA-F0-9]{4}-[a-fA-F0-9]{4}-[a-fA-F0-9]{12}",
            nillable=True,
        )
    )
    permission_grantee_object_type_name: str | None = sif_field(
        spec=FieldSpec(
            wire="PermissionGranteeObjectTypeName", scalar=Scalar.NORMALIZED_STRING, nillable=True
        )
    )
    permission_grantee_name: str | None = sif_field(
        spec=FieldSpec(wire="PermissionGranteeName", scalar=Scalar.NORMALIZED_STRING, nillable=True)
    )
    permission_grantee_relationship: str | None = sif_field(
        spec=FieldSpec(
            wire="PermissionGranteeRelationship", scalar=Scalar.NORMALIZED_STRING, nillable=True
        )
    )
    permission_comments: str | None = sif_field(
        spec=FieldSpec(wire="PermissionComments", scalar=Scalar.STRING, nillable=True)
    )


@dataclass(slots=True, kw_only=True, repr=False)
class ApplicableLaw(SifModel):
    """SIF ``ApplicableLaw``.

    .

    Attributes:
        applicable_country: We can type this, list of countries?
        applicable_law_name: The name of the law that must be observed for this individual.
        applicable_law_url: SIF ``ApplicableLawURL``.
    """

    applicable_country: str | None = sif_field(
        spec=FieldSpec(wire="ApplicableCountry", scalar=Scalar.NORMALIZED_STRING, required=True)
    )
    applicable_law_name: str | None = sif_field(
        spec=FieldSpec(wire="ApplicableLawName", scalar=Scalar.NORMALIZED_STRING, required=True)
    )
    applicable_law_url: str | None = sif_field(
        spec=FieldSpec(wire="ApplicableLawURL", scalar=Scalar.TOKEN, nillable=True)
    )


@dataclass(slots=True, kw_only=True, repr=False)
class CalendarDateInfo(SifModel):
    """SIF ``CalendarDateInfo``.

    Calendar date type information.

    Attributes:
        code: Code indicating the type of school day.
        other_code_list: SIF ``OtherCodeList``.
    """

    code: codes.CalendarEvent | str | None = sif_field(
        spec=FieldSpec(wire="Code", scalar=Scalar.TOKEN, code=codes.CalendarEvent, required=True)
    )
    other_code_list: list[OtherCode] | None = sif_field(
        spec=FieldSpec(
            wire="OtherCodeList",
            model=OtherCode,
            item="OtherCode",
            items_required=True,
            nillable=True,
        )
    )


@dataclass(slots=True, kw_only=True, repr=False)
class AttendanceInfo(SifModel):
    """SIF ``AttendanceInfo``.

    Information describing how the day relates to attendance.

    Attributes:
        counts_toward_attendance: Designates whether this date should be counted toward student
            attendance.
        attendance_value: Amount of the school day in which the student should be in attendance
            (Format is x.x; a student who should be in attendance a full day would be
            represented as 1.0). If CountsTowardAttendance equals Yes then AttendanceValue must
            be greater than zero.
    """

    counts_toward_attendance: codes.AttendanceInfoCountsTowardAttendance | str | None = sif_field(
        spec=FieldSpec(
            wire="CountsTowardAttendance",
            scalar=Scalar.TOKEN,
            code=codes.AttendanceInfoCountsTowardAttendance,
            required=True,
        )
    )
    attendance_value: str | None = sif_field(
        spec=FieldSpec(
            wire="AttendanceValue",
            scalar=Scalar.TOKEN,
            pattern="0|1|1\\.0|0\\.[0-9]",
            required=True,
        )
    )


@dataclass(slots=True, kw_only=True, repr=False)
class AttendanceCode(SifModel):
    """SIF ``AttendanceCode``.

    Code that describes the absence/attendance.

    Attributes:
        code: Code representing the absence/attendance.
        other_code_list: SIF ``OtherCodeList``.
    """

    code: codes.AttendanceCode | str | None = sif_field(
        spec=FieldSpec(wire="Code", scalar=Scalar.TOKEN, code=codes.AttendanceCode, required=True)
    )
    other_code_list: list[OtherCode] | None = sif_field(
        spec=FieldSpec(
            wire="OtherCodeList",
            model=OtherCode,
            item="OtherCode",
            items_required=True,
            nillable=True,
        )
    )


@dataclass(slots=True, kw_only=True, repr=False)
class CreationUser(SifModel):
    """SIF ``CreationUser``.

    Information about which staff member created this record.

    Attributes:
        type: The role of the staff member that created this record.
        user_id: Unique identifier of the user that created the attendance record. This will
            depend on the user and the source. The preferred identifier would be a RefId for a
            StaffPersonal, StudentContact, or StudentPersonal Object. However, the user may not
            be associated with any of these SIF objects. In that case a unique Id given by the
            source should be used.
    """

    type: codes.CreationUserType | str | None = sif_field(
        spec=FieldSpec(
            wire="Type",
            scalar=Scalar.TOKEN,
            code=codes.CreationUserType,
            kind=Kind.ATTRIBUTE,
            required=True,
        )
    )
    user_id: str | None = sif_field(
        spec=FieldSpec(wire="UserId", scalar=Scalar.NORMALIZED_STRING, required=True)
    )


@dataclass(slots=True, kw_only=True, repr=False)
class AuditInfo(SifModel):
    """SIF ``AuditInfo``.

    An audit trail to help determine who entered this event and when.

    Attributes:
        creation_user: Information about which staff member created this record.
        creation_date_time: The date and time this record was created.
    """

    creation_user: CreationUser | None = sif_field(
        spec=FieldSpec(wire="CreationUser", model=CreationUser, required=True)
    )
    creation_date_time: dt.datetime | None = sif_field(
        spec=FieldSpec(wire="CreationDateTime", scalar=Scalar.DATE_TIME, required=True)
    )


@dataclass(slots=True, kw_only=True, repr=False)
class AttendanceTime(SifModel):
    """SIF ``AttendanceTime``.

    Time span that the student entered or returned to school

    Attributes:
        attendance_type: Nature of the attendance e.g. 'Taken at Roll Call'
        attendance_code: Locally defined code for attendance.
        attendance_status: Approved or Unapproved status of this attendance code.
        start_time: The start of this particular time span.
        end_time: The end of this particular time span.
        duration_value: The amount of absence represented by AttendanceCode, up to three decimal
            places. May be greater than 1.0.
        time_table_subject_ref_id: RefId of TimeTableSubject
        attendance_note: Note related to this particular time span.
    """

    attendance_type: str | None = sif_field(
        spec=FieldSpec(wire="AttendanceType", scalar=Scalar.STRING, nillable=True)
    )
    attendance_code: AttendanceCode | None = sif_field(
        spec=FieldSpec(wire="AttendanceCode", model=AttendanceCode, required=True)
    )
    attendance_status: codes.AttendanceStatus | str | None = sif_field(
        spec=FieldSpec(
            wire="AttendanceStatus", scalar=Scalar.TOKEN, code=codes.AttendanceStatus, required=True
        )
    )
    start_time: dt.time | None = sif_field(
        spec=FieldSpec(wire="StartTime", scalar=Scalar.TIME, required=True)
    )
    end_time: dt.time | None = sif_field(
        spec=FieldSpec(wire="EndTime", scalar=Scalar.TIME, required=True)
    )
    duration_value: Decimal | None = sif_field(
        spec=FieldSpec(wire="DurationValue", scalar=Scalar.DECIMAL, minimum=0, nillable=True)
    )
    time_table_subject_ref_id: str | None = sif_field(
        spec=FieldSpec(
            wire="TimeTableSubjectRefId",
            scalar=Scalar.TOKEN,
            pattern="[a-fA-F0-9]{8}-[a-fA-F0-9]{4}-[a-fA-F0-9]{4}-[a-fA-F0-9]{4}-[a-fA-F0-9]{12}",
            nillable=True,
        )
    )
    attendance_note: str | None = sif_field(
        spec=FieldSpec(wire="AttendanceNote", scalar=Scalar.NORMALIZED_STRING, nillable=True)
    )


@dataclass(slots=True, kw_only=True, repr=False)
class TeacherCover(SifModel):
    """SIF ``TeacherCover``.

    Substructure to allow representing instances where teachers only take subsets of an event.
    Most typically, this occurs with exam supervision, where each teacher gets a 1-period duty.
    It also happens with schools with e.g. 4 long periods per day: a period of 1hr20mins can be
    split into 2 halves of 40 minutes each.

    Attributes:
        staff_personal_ref_id: The Id (GUID) of the StaffPersonal record for the teacher
            supervising the event or event subset.
        staff_local_id: LocalId of the StaffPersonal record for the teacher supervising the
            event or event subset.
        start_time: Start time for the subset of the event which the teacher supervises. If not
            present then we assume this teacher will be on the event for the full duration.
        finish_time: Finish time for the subset of the event which the teacher supervises. If
            not present then we assume this teacher will be on the event for the full duration.
            Either both or neither StartTime and FinishTime should be provided.
        credit: How the activity is credited, from the perspective of the teacher(s) supervising
            the event. If a teacher is substituting for the normal teacher supervising, the
            credit indicates how the substituting teacher is credited.
        supervision: How intensively the teacher supervises the activity.
        weighting: Weighting of credit assigned to teacher for activity. Assumes default of 1.0
            assigned for classroom duty.
    """

    staff_personal_ref_id: str | None = sif_field(
        spec=FieldSpec(
            wire="StaffPersonalRefId",
            scalar=Scalar.TOKEN,
            pattern="[a-fA-F0-9]{8}-[a-fA-F0-9]{4}-[a-fA-F0-9]{4}-[a-fA-F0-9]{4}-[a-fA-F0-9]{12}",
            required=True,
        )
    )
    staff_local_id: str | None = sif_field(
        spec=FieldSpec(wire="StaffLocalId", scalar=Scalar.NORMALIZED_STRING, nillable=True)
    )
    start_time: dt.time | None = sif_field(
        spec=FieldSpec(wire="StartTime", scalar=Scalar.TIME, nillable=True)
    )
    finish_time: dt.time | None = sif_field(
        spec=FieldSpec(wire="FinishTime", scalar=Scalar.TIME, nillable=True)
    )
    credit: codes.TeacherCoverCredit | str | None = sif_field(
        spec=FieldSpec(
            wire="Credit", scalar=Scalar.TOKEN, code=codes.TeacherCoverCredit, nillable=True
        )
    )
    supervision: codes.TeacherCoverSupervision | str | None = sif_field(
        spec=FieldSpec(
            wire="Supervision",
            scalar=Scalar.TOKEN,
            code=codes.TeacherCoverSupervision,
            nillable=True,
        )
    )
    weighting: Decimal | None = sif_field(
        spec=FieldSpec(wire="Weighting", scalar=Scalar.DECIMAL, nillable=True)
    )


@dataclass(slots=True, kw_only=True, repr=False)
class PeriodAttendance(SifModel):
    """SIF ``PeriodAttendance``.

    This container type allows recording of period level attendance for a student.

    Attributes:
        attendance_type: Nature of the attendance e.g. 'Taken at Roll Call'
        attendance_code: Locally defined code for attendance.
        attendance_status: Approved or Unapproved status of this attendance code.
        date: The date of the attendance event.
        session_info_ref_id: The GUID of the session that this attendance applies to.
        scheduled_activity_ref_id: The GUID of the ScheduledActivity Object attendance applies
            to.
        timetable_period: The period within which attendance is being reported, e.g. "4D".
        day_id: Day Id.
        start_time: Optional Start Time of Curriculum Session
        end_time: Optional End Time of Curriculum Session
        time_in: The time the student entered or returned to this class.
        time_out: The time the student left this class.
        time_table_cell_ref_id: The (GUID) of the piece of Curriculum (TT Grid) scheduled
        time_table_subject_ref_id: RefId of TimeTableSubject
        teacher_list: List of teachers
        room_list: List of rooms
        attendance_note: Note related to this particular attendance.
    """

    attendance_type: str | None = sif_field(
        spec=FieldSpec(wire="AttendanceType", scalar=Scalar.STRING, nillable=True)
    )
    attendance_code: AttendanceCode | None = sif_field(
        spec=FieldSpec(wire="AttendanceCode", model=AttendanceCode, required=True)
    )
    attendance_status: codes.AttendanceStatus | str | None = sif_field(
        spec=FieldSpec(
            wire="AttendanceStatus", scalar=Scalar.TOKEN, code=codes.AttendanceStatus, required=True
        )
    )
    date: dt.date | None = sif_field(spec=FieldSpec(wire="Date", scalar=Scalar.DATE, required=True))
    session_info_ref_id: str | None = sif_field(
        spec=FieldSpec(
            wire="SessionInfoRefId",
            scalar=Scalar.TOKEN,
            pattern="[a-fA-F0-9]{8}-[a-fA-F0-9]{4}-[a-fA-F0-9]{4}-[a-fA-F0-9]{4}-[a-fA-F0-9]{12}",
            nillable=True,
        )
    )
    scheduled_activity_ref_id: str | None = sif_field(
        spec=FieldSpec(
            wire="ScheduledActivityRefId",
            scalar=Scalar.TOKEN,
            pattern="[a-fA-F0-9]{8}-[a-fA-F0-9]{4}-[a-fA-F0-9]{4}-[a-fA-F0-9]{4}-[a-fA-F0-9]{12}",
            nillable=True,
        )
    )
    timetable_period: str | None = sif_field(
        spec=FieldSpec(wire="TimetablePeriod", scalar=Scalar.NORMALIZED_STRING, nillable=True)
    )
    day_id: str | None = sif_field(
        spec=FieldSpec(wire="DayId", scalar=Scalar.NORMALIZED_STRING, nillable=True)
    )
    start_time: dt.time | None = sif_field(
        spec=FieldSpec(wire="StartTime", scalar=Scalar.TIME, nillable=True)
    )
    end_time: dt.time | None = sif_field(
        spec=FieldSpec(wire="EndTime", scalar=Scalar.TIME, nillable=True)
    )
    time_in: dt.time | None = sif_field(
        spec=FieldSpec(wire="TimeIn", scalar=Scalar.TIME, nillable=True)
    )
    time_out: dt.time | None = sif_field(
        spec=FieldSpec(wire="TimeOut", scalar=Scalar.TIME, nillable=True)
    )
    time_table_cell_ref_id: str | None = sif_field(
        spec=FieldSpec(
            wire="TimeTableCellRefId",
            scalar=Scalar.TOKEN,
            pattern="[a-fA-F0-9]{8}-[a-fA-F0-9]{4}-[a-fA-F0-9]{4}-[a-fA-F0-9]{4}-[a-fA-F0-9]{12}",
            nillable=True,
        )
    )
    time_table_subject_ref_id: str | None = sif_field(
        spec=FieldSpec(
            wire="TimeTableSubjectRefId",
            scalar=Scalar.TOKEN,
            pattern="[a-fA-F0-9]{8}-[a-fA-F0-9]{4}-[a-fA-F0-9]{4}-[a-fA-F0-9]{4}-[a-fA-F0-9]{12}",
            nillable=True,
        )
    )
    teacher_list: list[TeacherCover] | None = sif_field(
        spec=FieldSpec(
            wire="TeacherList",
            model=TeacherCover,
            item="TeacherCover",
            items_required=True,
            nillable=True,
        )
    )
    room_list: list[str] | None = sif_field(
        spec=FieldSpec(
            wire="RoomList",
            scalar=Scalar.TOKEN,
            pattern="[a-fA-F0-9]{8}-[a-fA-F0-9]{4}-[a-fA-F0-9]{4}-[a-fA-F0-9]{4}-[a-fA-F0-9]{12}",
            item="RoomInfoRefId",
            items_required=True,
            nillable=True,
        )
    )
    attendance_note: str | None = sif_field(
        spec=FieldSpec(wire="AttendanceNote", scalar=Scalar.NORMALIZED_STRING, nillable=True)
    )


@dataclass(slots=True, kw_only=True, repr=False)
class TechnicalRequirements(SifModel):
    """SIF ``TechnicalRequirements``.

    List of Operating system, network, and other technical requirements for the activity, if
    applicable.

    Attributes:
        technical_requirement: an operating system, network, or other technical requirement.
    """

    technical_requirement: str | None = sif_field(
        spec=FieldSpec(wire="TechnicalRequirement", scalar=Scalar.STRING, nillable=True)
    )


@dataclass(slots=True, kw_only=True, repr=False)
class SoftwareRequirement(SifModel):
    """SIF ``SoftwareRequirement``.

    Contains information about a specific required piece of software.

    Attributes:
        software_title: This is the title of the specific software. This does not include the
            vendor. For example, Flash not Adobe.
        version: This includes the version of the specific software.
        vendor: This is the vendor of the specific software. For example, Adobe.
        os: This is the operating system and version. For example, Macintosh OS X 1.4.
    """

    software_title: str | None = sif_field(
        spec=FieldSpec(wire="SoftwareTitle", scalar=Scalar.STRING, required=True)
    )
    version: str | None = sif_field(
        spec=FieldSpec(wire="Version", scalar=Scalar.STRING, nillable=True)
    )
    vendor: str | None = sif_field(
        spec=FieldSpec(wire="Vendor", scalar=Scalar.STRING, nillable=True)
    )
    os: str | None = sif_field(spec=FieldSpec(wire="OS", scalar=Scalar.STRING, nillable=True))


@dataclass(slots=True, kw_only=True, repr=False)
class SourceObject(SifModel):
    """SIF ``SourceObject``.

    GUID assigned to the source object.

    Attributes:
        sif_ref_object: The type of learning object the source object is.
        value: The text of the element.
    """

    sif_ref_object: codes.SourceObjectSifRefObject | str | None = sif_field(
        spec=FieldSpec(
            wire="SIF_RefObject",
            scalar=Scalar.TOKEN,
            code=codes.SourceObjectSifRefObject,
            kind=Kind.ATTRIBUTE,
            required=True,
        )
    )
    value: str | None = sif_field(
        spec=FieldSpec(
            wire="",
            scalar=Scalar.TOKEN,
            pattern="[a-fA-F0-9]{8}-[a-fA-F0-9]{4}-[a-fA-F0-9]{4}-[a-fA-F0-9]{4}-[a-fA-F0-9]{12}",
            kind=Kind.TEXT,
            required=True,
        )
    )


@dataclass(slots=True, kw_only=True, repr=False)
class Duration(SifModel):
    """SIF ``Duration``.

    Time required to complete the activity.

    Attributes:
        units: Unit of time of the Duration value.
        value: The text of the element.
    """

    units: codes.DurationUnits | str | None = sif_field(
        spec=FieldSpec(
            wire="Units",
            scalar=Scalar.TOKEN,
            code=codes.DurationUnits,
            kind=Kind.ATTRIBUTE,
            required=True,
        )
    )
    value: int | None = sif_field(
        spec=FieldSpec(wire="", scalar=Scalar.UNSIGNED_INT, kind=Kind.TEXT, required=True)
    )


@dataclass(slots=True, kw_only=True, repr=False)
class ActivityTime(SifModel):
    """SIF ``ActivityTime``.

    Time structures for the activity.

    Attributes:
        creation_date: Creation date of the activity.
        duration: Time required to complete the activity.
        start_date: Date activity is started.
        finish_date: Date activity is finished.
        due_date: Date activity is due.
    """

    creation_date: dt.date | None = sif_field(
        spec=FieldSpec(wire="CreationDate", scalar=Scalar.DATE, required=True)
    )
    duration: Duration | None = sif_field(
        spec=FieldSpec(wire="Duration", model=Duration, nillable=True)
    )
    start_date: dt.date | None = sif_field(
        spec=FieldSpec(wire="StartDate", scalar=Scalar.DATE, nillable=True)
    )
    finish_date: dt.date | None = sif_field(
        spec=FieldSpec(wire="FinishDate", scalar=Scalar.DATE, nillable=True)
    )
    due_date: dt.date | None = sif_field(
        spec=FieldSpec(wire="DueDate", scalar=Scalar.DATE, nillable=True)
    )


@dataclass(slots=True, kw_only=True, repr=False)
class ActivityEvaluation(SifModel):
    """SIF ``ActivityEvaluation``.

    Field for non-numeric types of grading and evaluation such as "narrative."

    Attributes:
        evaluation_type: A qualifier for what type of evaluation this is. Valid values are
            "Inline" and "RefId". Inline values are contained in the optional Description
            element, RefIds are contained in the AssessmentRefId element.
        description: A free text description of the evaluation to be used for this activity
    """

    evaluation_type: codes.ActivityEvaluationEvaluationType | str | None = sif_field(
        spec=FieldSpec(
            wire="EvaluationType",
            scalar=Scalar.TOKEN,
            code=codes.ActivityEvaluationEvaluationType,
            kind=Kind.ATTRIBUTE,
            required=True,
            privacy=Privacy.LOW,
        )
    )
    description: str | None = sif_field(
        spec=FieldSpec(wire="Description", scalar=Scalar.STRING, nillable=True, privacy=Privacy.LOW)
    )


@dataclass(slots=True, kw_only=True, repr=False)
class SchoolProgram(SifModel):
    """SIF ``SchoolProgram``.

    Attributes:
        category: Program Category
        type: Program Type
        other_code_list: List of other codes or strings that crosswalk to or serve as
            translations of the Code element paired with this common element. If Code changes
            and OtherCodes are supported, both Code and all associated OtherCode elements must
            be present.
    """

    category: str | None = sif_field(
        spec=FieldSpec(wire="Category", scalar=Scalar.NORMALIZED_STRING, nillable=True)
    )
    type: str | None = sif_field(
        spec=FieldSpec(wire="Type", scalar=Scalar.NORMALIZED_STRING, required=True)
    )
    other_code_list: list[OtherCode] | None = sif_field(
        spec=FieldSpec(
            wire="OtherCodeList",
            model=OtherCode,
            item="OtherCode",
            items_required=True,
            nillable=True,
        )
    )


@dataclass(slots=True, kw_only=True, repr=False)
class StudentActivity(SifModel):
    """SIF ``StudentActivity``.

    Information regarding the co-curricular or extra-curricular activity.

    Attributes:
        code: Code identifying the co-curricular or extra-curricular activity.
        other_code_list: List of other codes or strings that crosswalk to or serve as
            translations of the Code element paired with this common element. If Code changes
            and OtherCodes are supported, both Code and all associated OtherCode elements must
            be present.
    """

    code: codes.ActivityInvolvementCode | str | None = sif_field(
        spec=FieldSpec(
            wire="Code", scalar=Scalar.TOKEN, code=codes.ActivityInvolvementCode, required=True
        )
    )
    other_code_list: list[OtherCode] | None = sif_field(
        spec=FieldSpec(
            wire="OtherCodeList",
            model=OtherCode,
            item="OtherCode",
            items_required=True,
            nillable=True,
        )
    )


@dataclass(slots=True, kw_only=True, repr=False)
class LocationRefId(SifModel):
    """SIF ``LocationRefId``.

    RefId of the location object if the location is a SIF Object such as

    Attributes:
        sif_ref_object: Type of SIF Object
        value: The text of the element.
    """

    sif_ref_object: codes.LocationRefIdSifRefObject | str | None = sif_field(
        spec=FieldSpec(
            wire="SIF_RefObject",
            scalar=Scalar.TOKEN,
            code=codes.LocationRefIdSifRefObject,
            kind=Kind.ATTRIBUTE,
            required=True,
        )
    )
    value: str | None = sif_field(
        spec=FieldSpec(
            wire="",
            scalar=Scalar.TOKEN,
            pattern="[a-fA-F0-9]{8}-[a-fA-F0-9]{4}-[a-fA-F0-9]{4}-[a-fA-F0-9]{4}-[a-fA-F0-9]{12}",
            kind=Kind.TEXT,
            required=True,
        )
    )


@dataclass(slots=True, kw_only=True, repr=False)
class Location(SifModel):
    """SIF ``Location``.

    Attributes:
        type: SIF ``Type``.
        location_name: Name of the location.
        location_ref_id: RefId of the location object if the location is a SIF Object such as
    """

    type: codes.LocationType | str | None = sif_field(
        spec=FieldSpec(
            wire="Type", scalar=Scalar.TOKEN, code=codes.LocationType, kind=Kind.ATTRIBUTE
        )
    )
    location_name: str | None = sif_field(
        spec=FieldSpec(wire="LocationName", scalar=Scalar.TOKEN, nillable=True)
    )
    location_ref_id: LocationRefId | None = sif_field(
        spec=FieldSpec(wire="LocationRefId", model=LocationRefId, nillable=True)
    )


@dataclass(slots=True, kw_only=True, repr=False)
class ProgramFundingSource(SifModel):
    """SIF ``ProgramFundingSource``.

    Funding source of the special program

    Attributes:
        code: Funding source for the program, may be more than one.
        other_code_list: List of other codes or strings that crosswalk to or serve as
            translations of the Code element paired with this common element. If Code changes
            and OtherCodes are supported, both Code and all associated OtherCode elements must
            be present.
    """

    code: codes.ProgramFundingSourceCode | str | None = sif_field(
        spec=FieldSpec(
            wire="Code", scalar=Scalar.TOKEN, code=codes.ProgramFundingSourceCode, required=True
        )
    )
    other_code_list: list[OtherCode] | None = sif_field(
        spec=FieldSpec(
            wire="OtherCodeList",
            model=OtherCode,
            item="OtherCode",
            items_required=True,
            nillable=True,
        )
    )


@dataclass(slots=True, kw_only=True, repr=False)
class ReferralSource(SifModel):
    """SIF ``ReferralSource``.

    Attributes:
        code: The method by which a student was identified for referral to a particular program.
        other_code_list: List of other codes or strings that crosswalk to or serve as
            translations of the Code element paired with this common element. If Code changes
            and OtherCodes are supported, both Code and all associated OtherCode elements must
            be present.
    """

    code: codes.AUCodeSets0792IdentificationProcedure | str | None = sif_field(
        spec=FieldSpec(
            wire="Code",
            scalar=Scalar.TOKEN,
            code=codes.AUCodeSets0792IdentificationProcedure,
            required=True,
        )
    )
    other_code_list: list[OtherCode] | None = sif_field(
        spec=FieldSpec(
            wire="OtherCodeList",
            model=OtherCode,
            item="OtherCode",
            items_required=True,
            nillable=True,
        )
    )


@dataclass(slots=True, kw_only=True, repr=False)
class ProgramStatus(SifModel):
    """SIF ``ProgramStatus``.

    Attributes:
        code: The current status of the student's program participation.
        other_code_list: SIF ``OtherCodeList``.
    """

    code: codes.ProgramStatusCode | str | None = sif_field(
        spec=FieldSpec(
            wire="Code", scalar=Scalar.TOKEN, code=codes.ProgramStatusCode, required=True
        )
    )
    other_code_list: list[OtherCode] | None = sif_field(
        spec=FieldSpec(
            wire="OtherCodeList",
            model=OtherCode,
            item="OtherCode",
            items_required=True,
            nillable=True,
        )
    )


@dataclass(slots=True, kw_only=True, repr=False)
class ProgramAvailability(SifModel):
    """SIF ``ProgramAvailability``.

    Attributes:
        code: Describes the availability of the program.
        other_code_list: List of other codes or strings that crosswalk to or serve as
            translations of the Code element paired with this common element. If Code changes
            and OtherCodes are supported, both Code and all associated OtherCode elements must
            be present. .
    """

    code: codes.AUCodeSets0211ProgramAvailability | str | None = sif_field(
        spec=FieldSpec(
            wire="Code",
            scalar=Scalar.TOKEN,
            code=codes.AUCodeSets0211ProgramAvailability,
            required=True,
        )
    )
    other_code_list: list[OtherCode] | None = sif_field(
        spec=FieldSpec(
            wire="OtherCodeList",
            model=OtherCode,
            item="OtherCode",
            items_required=True,
            nillable=True,
        )
    )


@dataclass(slots=True, kw_only=True, repr=False)
class CalculationRule(SifModel):
    """SIF ``CalculationRule``.

    Rule for calculating the aggregate statistic

    Attributes:
        type: SIF ``Type``.
        value: The text of the element.
    """

    type: codes.CalculationRuleType | str | None = sif_field(
        spec=FieldSpec(
            wire="Type",
            scalar=Scalar.TOKEN,
            code=codes.CalculationRuleType,
            kind=Kind.ATTRIBUTE,
            required=True,
            privacy=Privacy.LOW,
        )
    )
    value: str | None = sif_field(
        spec=FieldSpec(wire="", scalar=Scalar.STRING, kind=Kind.TEXT, required=True)
    )


@dataclass(slots=True, kw_only=True, repr=False)
class ExclusionRule(SifModel):
    """SIF ``ExclusionRule``.

    Rule for which statistic may not be reported

    Attributes:
        type: SIF ``Type``.
        value: The text of the element.
    """

    type: codes.ExclusionRuleType | str | None = sif_field(
        spec=FieldSpec(
            wire="Type",
            scalar=Scalar.TOKEN,
            code=codes.ExclusionRuleType,
            kind=Kind.ATTRIBUTE,
            required=True,
        )
    )
    value: str | None = sif_field(
        spec=FieldSpec(wire="", scalar=Scalar.STRING, kind=Kind.TEXT, required=True)
    )


@dataclass(slots=True, kw_only=True, repr=False)
class SoftwareVendorInfoContainer(SifModel):
    """SIF ``SoftwareVendorInfoContainer``.

    Container for elements containing information on the Software Product and Vendor.

    Attributes:
        software_product: Product used to create the Submission.
        software_version: Version of the software used to create the Submission.
    """

    software_product: str | None = sif_field(
        spec=FieldSpec(wire="SoftwareProduct", scalar=Scalar.NORMALIZED_STRING, required=True)
    )
    software_version: str | None = sif_field(
        spec=FieldSpec(wire="SoftwareVersion", scalar=Scalar.NORMALIZED_STRING, required=True)
    )


@dataclass(slots=True, kw_only=True, repr=False)
class EntityContactInfo(SifModel):
    """SIF ``EntityContactInfo``.

    Common element used to supply information for a contact person at a school, LEA, or other
    institution.

    Attributes:
        name: Name of the Contact Person for this entity. Note: For an AG Submission, Given Name
            and Surname are Mandatory.
        position_title: The contact person's position title.
        role: Role played by this contact in this instance.
        registration_details: Registration Details of the Contact.
        qualifications: Qualifications of the Contact.
        address: Address of the contact.
        email: Email address of the contact.
        phone_number: Phone number of the contact.
    """

    name: Name | None = sif_field(spec=FieldSpec(wire="Name", model=Name, required=True))
    position_title: str | None = sif_field(
        spec=FieldSpec(wire="PositionTitle", scalar=Scalar.NORMALIZED_STRING, nillable=True)
    )
    role: str | None = sif_field(
        spec=FieldSpec(wire="Role", scalar=Scalar.NORMALIZED_STRING, nillable=True)
    )
    registration_details: str | None = sif_field(
        spec=FieldSpec(wire="RegistrationDetails", scalar=Scalar.NORMALIZED_STRING, nillable=True)
    )
    qualifications: str | None = sif_field(
        spec=FieldSpec(wire="Qualifications", scalar=Scalar.NORMALIZED_STRING, nillable=True)
    )
    address: Address | None = sif_field(
        spec=FieldSpec(wire="Address", model=Address, nillable=True)
    )
    email: Email | None = sif_field(spec=FieldSpec(wire="Email", model=Email, required=True))
    phone_number: PhoneNumber | None = sif_field(
        spec=FieldSpec(wire="PhoneNumber", model=PhoneNumber, required=True)
    )


@dataclass(slots=True, kw_only=True, repr=False)
class AGContextualQuestion(SifModel):
    """SIF ``AGContextualQuestion``.

    The AG contextual question.

    Attributes:
        ag_context_code: AG Context Question.
        ag_answer: Associated Answer.
    """

    ag_context_code: codes.AGContextQuestion | str | None = sif_field(
        spec=FieldSpec(
            wire="AGContextCode", scalar=Scalar.TOKEN, code=codes.AGContextQuestion, required=True
        )
    )
    ag_answer: str | None = sif_field(
        spec=FieldSpec(wire="AGAnswer", scalar=Scalar.STRING, required=True)
    )


@dataclass(slots=True, kw_only=True, repr=False)
class AGParent(SifModel):
    """SIF ``AGParent``.

    Parent Name and Address for AG Collections.

    Attributes:
        parent_name: Name of Parent for the AG Address Collection. Note: Type attribute value of
            LGL must be used here
        address_same_as_student: Is this address the same as the Student's?
        parent_address: Residential Address of Parent for the AG Address Collection.
    """

    parent_name: NameOfRecord | None = sif_field(
        spec=FieldSpec(wire="ParentName", model=NameOfRecord, required=True)
    )
    address_same_as_student: codes.YesOrNoCategory | str | None = sif_field(
        spec=FieldSpec(
            wire="AddressSameAsStudent",
            scalar=Scalar.TOKEN,
            code=codes.YesOrNoCategory,
            required=True,
        )
    )
    parent_address: Address | None = sif_field(
        spec=FieldSpec(wire="ParentAddress", model=Address, required=True)
    )


@dataclass(slots=True, kw_only=True, repr=False)
class AddressCollectionStudent(SifModel):
    """SIF ``AddressCollectionStudent``.

    The student and addresses being reported on.

    Attributes:
        local_id: The locally-assigned identifier for this student.
        education_level: Primary or Secondary for AG Collection reporting.
        boarding_status: Is this student a Boarding or Day Student for AG Collection reporting?
        reporting_parent2: Is this student reporting a 2nd Parent for the Address Collection?
        student_address: Residential Address of the student for the AG Address Collection.
        parent1: Name and address of Parent1 for the AG Address Collection.
        parent2: Name and address of Parent2 for the AG Address Collection.
    """

    local_id: str | None = sif_field(
        spec=FieldSpec(wire="LocalId", scalar=Scalar.NORMALIZED_STRING, required=True)
    )
    education_level: codes.EducationLevel | str | None = sif_field(
        spec=FieldSpec(
            wire="EducationLevel", scalar=Scalar.TOKEN, code=codes.EducationLevel, required=True
        )
    )
    boarding_status: codes.Boarding | str | None = sif_field(
        spec=FieldSpec(
            wire="BoardingStatus", scalar=Scalar.TOKEN, code=codes.Boarding, nillable=True
        )
    )
    reporting_parent2: codes.AddressCollectionStudentReportingParent2 | str | None = sif_field(
        spec=FieldSpec(
            wire="ReportingParent2",
            scalar=Scalar.TOKEN,
            code=codes.AddressCollectionStudentReportingParent2,
            required=True,
        )
    )
    student_address: Address | None = sif_field(
        spec=FieldSpec(wire="StudentAddress", model=Address, required=True)
    )
    parent1: AGParent | None = sif_field(
        spec=FieldSpec(wire="Parent1", model=AGParent, required=True)
    )
    parent2: AGParent | None = sif_field(
        spec=FieldSpec(wire="Parent2", model=AGParent, nillable=True)
    )


@dataclass(slots=True, kw_only=True, repr=False)
class AddressCollectionReporting(SifModel):
    """SIF ``AddressCollectionReporting``.

    The AddressCollection being reported on.

    Attributes:
        commonwealth_id: Commonwealth identifier for this school/campus or entity being reported
            on.
        entity_name: Name of the Entity who this submission is for, if a School, it will be the
            SchoolName.
        entity_contact: Information on the Contact for the submission.
        ag_contextual_question_list: A list of questions to set the context for the AG
            Collection.
        address_collection_student_list: A list of Students being reported on for this Address
            Collection.
    """

    commonwealth_id: str | None = sif_field(
        spec=FieldSpec(wire="CommonwealthId", scalar=Scalar.NORMALIZED_STRING, required=True)
    )
    entity_name: str | None = sif_field(
        spec=FieldSpec(wire="EntityName", scalar=Scalar.NORMALIZED_STRING, nillable=True)
    )
    entity_contact: EntityContactInfo | None = sif_field(
        spec=FieldSpec(wire="EntityContact", model=EntityContactInfo, required=True)
    )
    ag_contextual_question_list: list[AGContextualQuestion] | None = sif_field(
        spec=FieldSpec(
            wire="AGContextualQuestionList",
            model=AGContextualQuestion,
            item="AGContextualQuestion",
            nillable=True,
        )
    )
    address_collection_student_list: list[AddressCollectionStudent] | None = sif_field(
        spec=FieldSpec(
            wire="AddressCollectionStudentList",
            model=AddressCollectionStudent,
            item="AddressCollectionStudent",
            items_required=True,
            nillable=True,
        )
    )


@dataclass(slots=True, kw_only=True, repr=False)
class CensusStaff(SifModel):
    """SIF ``CensusStaff``.

    The cohort of staff being reported on.

    Attributes:
        staff_cohort_id: The locally assigned identifier for this staff cohort.
        staff_activity: The major function which the staff members are spending their time
            performing e.g. teaching. Limited to the values of 1100 - Teacher in school n.f.d.,
            1103 - Principal, 1200 -Specialist support in school n.f.d., 1300 - Administration
            and clerical in school n.f.d., 1400 - Building Operations in school n.f.d. for
            Census Reporting.
        cohort_gender: Gender of staff for this cohort. Collection cohorts are male, female or
            other.
        cohort_indigenous_type: Indigenous Indicator of the staff for this cohort.
        primary_fte: For each member of the cohort, on a full-time-equivalent basis, the
            proportion of the staff member’s job that goes toward supporting the primary school
            component of the location. For staff at combined (primary and secondary) locations,
            this field plus the secondary FTE field equals the total FTE for the staff member’s
            job. (Format is x.x, with a full time workload being equal to 1 FTE. Primary FTE
            plus Secondary FTE should not exceed 1.
        secondary_fte: For each member of the cohort, on a full-time-equivalent basis, the
            proportion of the staff member’s job that goes toward supporting the primary school
            component of the location. For staff at combined (primary and secondary) locations,
            this field plus the secondary FTE field equals the total FTE for the staff member’s
            job. (Format is x.x, with a full time workload being equal to 1 FTE. Primary FTE
            plus Secondary FTE should not exceed 1.
        job_fte: The full-time-equivalent measure of the job for each member of the cohort.
            (Format is x.x, with a full time workload being equal to 1 FTE.) Note: This field is
            used instead of Primary FTE and Secondary FTE, where the client is a system or
            diocese office and is not a school location where primary or secondary education is
            delivered.
        headcount: Count of staff for this cohort.
    """

    staff_cohort_id: str | None = sif_field(
        spec=FieldSpec(wire="StaffCohortId", scalar=Scalar.NORMALIZED_STRING, required=True)
    )
    staff_activity: StaffActivityExtension | None = sif_field(
        spec=FieldSpec(wire="StaffActivity", model=StaffActivityExtension, required=True)
    )
    cohort_gender: codes.CensusStaffCohortGender | str | None = sif_field(
        spec=FieldSpec(
            wire="CohortGender",
            scalar=Scalar.TOKEN,
            code=codes.CensusStaffCohortGender,
            required=True,
        )
    )
    cohort_indigenous_type: codes.CensusStaffCohortIndigenousType | str | None = sif_field(
        spec=FieldSpec(
            wire="CohortIndigenousType",
            scalar=Scalar.TOKEN,
            code=codes.CensusStaffCohortIndigenousType,
            required=True,
        )
    )
    primary_fte: str | None = sif_field(
        spec=FieldSpec(
            wire="PrimaryFTE", scalar=Scalar.TOKEN, pattern="0|1|1\\.0|0\\.[0-9]", nillable=True
        )
    )
    secondary_fte: str | None = sif_field(
        spec=FieldSpec(
            wire="SecondaryFTE", scalar=Scalar.TOKEN, pattern="0|1|1\\.0|0\\.[0-9]", nillable=True
        )
    )
    job_fte: str | None = sif_field(
        spec=FieldSpec(
            wire="JobFTE", scalar=Scalar.TOKEN, pattern="[0-9]+|[0-9]+\\.[0-9]", nillable=True
        )
    )
    headcount: int | None = sif_field(
        spec=FieldSpec(wire="Headcount", scalar=Scalar.UNSIGNED_INT, required=True)
    )


@dataclass(slots=True, kw_only=True, repr=False)
class CensusStudent(SifModel):
    """SIF ``CensusStudent``.

    The student cohort being reported on.

    Attributes:
        student_cohort_id: The locally assigned identifier for this student cohort.
        year_level: Year Level of this cohort.
        census_age: Age of the Student calculated for Non-gov Census reporting. Age must be
            provided as on 1 July for the reporting year.
        cohort_gender: Gender of students for this cohort. Collection cohorts are male, female
            or other.
        cohort_indigenous_type: Indigenous indicator of the students for this cohort.
        education_mode: The type of education being delivered to the students for this cohort.
            Is this student a Boarding, Day or a Distance Education Student for Non-gov Census
            reporting?
        student_on_visa: Students who are not Australian citizens are students on a visa.
        overseas_student: Overseas students are students who are on a visa specifically related
            to studying in Australia. You must always report overseas students as students on
            visas.
        disability_level_of_adjustment: Level of adjustment for students with disability using
            the Nationally Consistent Collection of Data on Students with Disability (NCCD)
            model. None if there is no adjustment.
        disability_category: Category for students with disability using the Nationally
            Consistent Collection of Data on Students with Disability (NCCD) model. None if no
            disability.
        fte: Full-time equivalent for the student cohort e.g. a cohort of students who attend
            50% of time would be represented as 0.5.
        headcount: Count of students for this cohort.
    """

    student_cohort_id: str | None = sif_field(
        spec=FieldSpec(wire="StudentCohortId", scalar=Scalar.NORMALIZED_STRING, required=True)
    )
    year_level: YearLevel | None = sif_field(
        spec=FieldSpec(wire="YearLevel", model=YearLevel, required=True)
    )
    census_age: int | None = sif_field(
        spec=FieldSpec(wire="CensusAge", scalar=Scalar.UNSIGNED_INT, required=True)
    )
    cohort_gender: codes.CensusStudentCohortGender | str | None = sif_field(
        spec=FieldSpec(
            wire="CohortGender",
            scalar=Scalar.TOKEN,
            code=codes.CensusStudentCohortGender,
            required=True,
        )
    )
    cohort_indigenous_type: codes.CensusStudentCohortIndigenousType | str | None = sif_field(
        spec=FieldSpec(
            wire="CohortIndigenousType",
            scalar=Scalar.TOKEN,
            code=codes.CensusStudentCohortIndigenousType,
            required=True,
        )
    )
    education_mode: codes.CensusStudentEducationMode | str | None = sif_field(
        spec=FieldSpec(
            wire="EducationMode",
            scalar=Scalar.TOKEN,
            code=codes.CensusStudentEducationMode,
            required=True,
        )
    )
    student_on_visa: codes.CensusStudentStudentOnVisa | str | None = sif_field(
        spec=FieldSpec(
            wire="StudentOnVisa",
            scalar=Scalar.TOKEN,
            code=codes.CensusStudentStudentOnVisa,
            required=True,
        )
    )
    overseas_student: codes.CensusStudentOverseasStudent | str | None = sif_field(
        spec=FieldSpec(
            wire="OverseasStudent",
            scalar=Scalar.TOKEN,
            code=codes.CensusStudentOverseasStudent,
            required=True,
        )
    )
    disability_level_of_adjustment: codes.NCCDAdjustment | str | None = sif_field(
        spec=FieldSpec(
            wire="DisabilityLevelOfAdjustment",
            scalar=Scalar.TOKEN,
            code=codes.NCCDAdjustment,
            required=True,
        )
    )
    disability_category: codes.NCCDDisability | str | None = sif_field(
        spec=FieldSpec(
            wire="DisabilityCategory", scalar=Scalar.TOKEN, code=codes.NCCDDisability, required=True
        )
    )
    fte: str | None = sif_field(
        spec=FieldSpec(
            wire="FTE", scalar=Scalar.TOKEN, pattern="0|1|1\\.00?|0\\.[0-9][0-9]?", required=True
        )
    )
    headcount: int | None = sif_field(
        spec=FieldSpec(wire="Headcount", scalar=Scalar.UNSIGNED_INT, required=True)
    )


@dataclass(slots=True, kw_only=True, repr=False)
class CensusReporting(SifModel):
    """SIF ``CensusReporting``.

    The Census being reported on.

    Attributes:
        entity_level: Level of the Submission, current valid values "System", "Office",
            "Location", "Special School Location".
        commonwealth_id: Commonwealth identifier for this school/campus or entity being reported
            on.
        entity_name: Name of the Entity who this submission is for, if a School, it will be the
            SchoolName.
        entity_contact: Information on the Contact for the submission.
        census_staff_list: A list of Staff being reported on for this Census Collection.
        census_student_list: A list of Students being reported on for this Census Collection.
    """

    entity_level: str | None = sif_field(
        spec=FieldSpec(wire="EntityLevel", scalar=Scalar.NORMALIZED_STRING, nillable=True)
    )
    commonwealth_id: str | None = sif_field(
        spec=FieldSpec(wire="CommonwealthId", scalar=Scalar.NORMALIZED_STRING, required=True)
    )
    entity_name: str | None = sif_field(
        spec=FieldSpec(wire="EntityName", scalar=Scalar.NORMALIZED_STRING, nillable=True)
    )
    entity_contact: EntityContactInfo | None = sif_field(
        spec=FieldSpec(wire="EntityContact", model=EntityContactInfo, required=True)
    )
    census_staff_list: list[CensusStaff] | None = sif_field(
        spec=FieldSpec(
            wire="CensusStaffList",
            model=CensusStaff,
            item="CensusStaff",
            items_required=True,
            nillable=True,
        )
    )
    census_student_list: list[CensusStudent] | None = sif_field(
        spec=FieldSpec(
            wire="CensusStudentList",
            model=CensusStudent,
            item="CensusStudent",
            items_required=True,
            nillable=True,
        )
    )


@dataclass(slots=True, kw_only=True, repr=False)
class ReportingAuthority(SifModel):
    """SIF ``ReportingAuthority``.

    A reporting authority included in a collection or vertical reporting object.

    Attributes:
        name: Name of authority.
        system: System of authority if Systemic.
        authority_id: Identifier for the authority. The scope of the identifier will be set by
            the collection agency; for Commonwealth collections, it shall be the CommonwealthId.
    """

    name: str | None = sif_field(
        spec=FieldSpec(wire="Name", scalar=Scalar.NORMALIZED_STRING, required=True)
    )
    system: str | None = sif_field(
        spec=FieldSpec(wire="System", scalar=Scalar.NORMALIZED_STRING, nillable=True)
    )
    authority_id: str | None = sif_field(
        spec=FieldSpec(wire="AuthorityId", scalar=Scalar.NORMALIZED_STRING, nillable=True)
    )


@dataclass(slots=True, kw_only=True, repr=False)
class Signatory(SifModel):
    """SIF ``Signatory``.

    Personal details and signature of a party who signs off on an object as a binding
    endorsement.

    Attributes:
        name: Name of signatory.
        role: Role or position of signatory.
        organisation: Organisation or Company within which the signatory exercises their
            authority.
        signature: This element defines the signature of the signatory as an image. If
            SubmitterSignatureImageType is "URL", this is the location of the picture in [JPEG]
            format; if SubmitterSignatureImageType is "JPEG", this is the [JPEG] image data
            encoded using the Base64 Content-Transfer-Encoding defined in Section 6.8 of [RFC
            2045].
        signature_image_type: The way the Signature picture type is specified.
        date: Date of the signature.
    """

    name: str | None = sif_field(
        spec=FieldSpec(wire="Name", scalar=Scalar.NORMALIZED_STRING, required=True)
    )
    role: str | None = sif_field(
        spec=FieldSpec(
            wire="Role", scalar=Scalar.NORMALIZED_STRING, nillable=True, privacy=Privacy.LOW
        )
    )
    organisation: str | None = sif_field(
        spec=FieldSpec(
            wire="Organisation", scalar=Scalar.NORMALIZED_STRING, nillable=True, privacy=Privacy.LOW
        )
    )
    signature: str | None = sif_field(
        spec=FieldSpec(wire="Signature", scalar=Scalar.TOKEN, required=True, privacy=Privacy.HIGH)
    )
    signature_image_type: codes.PictureSource | str | None = sif_field(
        spec=FieldSpec(
            wire="SignatureImageType",
            scalar=Scalar.TOKEN,
            code=codes.PictureSource,
            required=True,
            privacy=Privacy.LOW,
        )
    )
    date: dt.date | None = sif_field(
        spec=FieldSpec(wire="Date", scalar=Scalar.DATE, required=True, privacy=Privacy.LOW)
    )


@dataclass(slots=True, kw_only=True, repr=False)
class AGRound(SifModel):
    """SIF ``AGRound``.

    Details of a particular round available for AG Collection.

    Attributes:
        round_code: Code of the particular AGCollection round.
        round_name: Name of the particular AGCollection round.
        start_date: Start date of the particular AGCollection round.
        due_date: Due date of the particular AGCollection round.
        end_date: End date of the particular AGCollection round.
    """

    round_code: str | None = sif_field(
        spec=FieldSpec(wire="RoundCode", scalar=Scalar.NORMALIZED_STRING, required=True)
    )
    round_name: str | None = sif_field(
        spec=FieldSpec(wire="RoundName", scalar=Scalar.NORMALIZED_STRING, required=True)
    )
    start_date: dt.date | None = sif_field(
        spec=FieldSpec(wire="StartDate", scalar=Scalar.DATE, required=True)
    )
    due_date: dt.date | None = sif_field(
        spec=FieldSpec(wire="DueDate", scalar=Scalar.DATE, required=True)
    )
    end_date: dt.date | None = sif_field(
        spec=FieldSpec(wire="EndDate", scalar=Scalar.DATE, required=True)
    )


@dataclass(slots=True, kw_only=True, repr=False)
class AGRule(SifModel):
    """SIF ``AGRule``.

    Rule.

    Attributes:
        ag_rule_code: Collection Data Rule Code.
        ag_rule_comment: Comment associated with a Rule.
        ag_rule_response: Response associated with a Rule comment on response to a submission.
        ag_rule_status: Status associated with a particular Rule, if there is one.
    """

    ag_rule_code: str | None = sif_field(
        spec=FieldSpec(wire="AGRuleCode", scalar=Scalar.NORMALIZED_STRING, nillable=True)
    )
    ag_rule_comment: str | None = sif_field(
        spec=FieldSpec(wire="AGRuleComment", scalar=Scalar.NORMALIZED_STRING, nillable=True)
    )
    ag_rule_response: str | None = sif_field(
        spec=FieldSpec(wire="AGRuleResponse", scalar=Scalar.NORMALIZED_STRING, nillable=True)
    )
    ag_rule_status: str | None = sif_field(
        spec=FieldSpec(wire="AGRuleStatus", scalar=Scalar.NORMALIZED_STRING, nillable=True)
    )


@dataclass(slots=True, kw_only=True, repr=False)
class AGReportingObjectResponse(SifModel):
    """SIF ``AGReportingObjectResponse``.

    The AG Reporting Object's response.

    Attributes:
        submitted_ref_id: Original Reporting RefId of the submission.
        sif_ref_id: AG assigned for a submission (they can be the same as the original
            submission but at the discretion of the AG). Only required to be sent if different
            from the initial RefId submitted.
        http_status_code: HTTP Status Code of the original submission.
        error_text: Text associated with an error status.
        commonwealth_id: Commonwealth identifier for this school/campus or entity being reported
            on.
        entity_name: Name of the Entity who this submission is for, if a School, it will be the
            SchoolName.
        ag_submission_status_code: AG Status Code of the entity's submission.
        ag_rule_list: A list of Rules associated with this submission.
    """

    submitted_ref_id: str | None = sif_field(
        spec=FieldSpec(
            wire="SubmittedRefId",
            scalar=Scalar.TOKEN,
            pattern="[a-fA-F0-9]{8}-[a-fA-F0-9]{4}-[a-fA-F0-9]{4}-[a-fA-F0-9]{4}-[a-fA-F0-9]{12}",
            nillable=True,
        )
    )
    sif_ref_id: str | None = sif_field(
        spec=FieldSpec(
            wire="SIFRefId",
            scalar=Scalar.TOKEN,
            pattern="[a-fA-F0-9]{8}-[a-fA-F0-9]{4}-[a-fA-F0-9]{4}-[a-fA-F0-9]{4}-[a-fA-F0-9]{12}",
            nillable=True,
        )
    )
    http_status_code: str | None = sif_field(
        spec=FieldSpec(wire="HTTPStatusCode", scalar=Scalar.STRING, nillable=True)
    )
    error_text: str | None = sif_field(
        spec=FieldSpec(wire="ErrorText", scalar=Scalar.NORMALIZED_STRING, nillable=True)
    )
    commonwealth_id: str | None = sif_field(
        spec=FieldSpec(wire="CommonwealthId", scalar=Scalar.NORMALIZED_STRING, required=True)
    )
    entity_name: str | None = sif_field(
        spec=FieldSpec(wire="EntityName", scalar=Scalar.NORMALIZED_STRING, nillable=True)
    )
    ag_submission_status_code: codes.AGSubmissionStatus | str | None = sif_field(
        spec=FieldSpec(
            wire="AGSubmissionStatusCode",
            scalar=Scalar.TOKEN,
            code=codes.AGSubmissionStatus,
            required=True,
        )
    )
    ag_rule_list: list[AGRule] | None = sif_field(
        spec=FieldSpec(wire="AGRuleList", model=AGRule, item="AGRule", nillable=True)
    )


@dataclass(slots=True, kw_only=True, repr=False)
class FQContextualQuestion(SifModel):
    """SIF ``FQContextualQuestion``.

    The FQItem contextual question.

    Attributes:
        fq_context: Context Question.
        fq_answer: Associated Answer.
    """

    fq_context: str | None = sif_field(
        spec=FieldSpec(wire="FQContext", scalar=Scalar.STRING, required=True)
    )
    fq_answer: str | None = sif_field(
        spec=FieldSpec(wire="FQAnswer", scalar=Scalar.STRING, required=True)
    )


@dataclass(slots=True, kw_only=True, repr=False)
class FQItem(SifModel):
    """SIF ``FQItem``.

    The FQItem being reported on.

    Attributes:
        fq_item_code: Financial Questionnaire Item Code
        tuition_amount: Amount associated with Tuition.
        boarding_amount: Amount associated with Boarding.
        system_amount: Amount associated with the System.
        diocese_amount: Amount associated with the Diocese.
        fq_comments: Comments associated with a FQ Item
    """

    fq_item_code: str | None = sif_field(
        spec=FieldSpec(wire="FQItemCode", scalar=Scalar.STRING, required=True)
    )
    tuition_amount: Decimal | None = sif_field(
        spec=FieldSpec(wire="TuitionAmount", scalar=Scalar.DECIMAL, nillable=True)
    )
    boarding_amount: Decimal | None = sif_field(
        spec=FieldSpec(wire="BoardingAmount", scalar=Scalar.DECIMAL, nillable=True)
    )
    system_amount: Decimal | None = sif_field(
        spec=FieldSpec(wire="SystemAmount", scalar=Scalar.DECIMAL, nillable=True)
    )
    diocese_amount: Decimal | None = sif_field(
        spec=FieldSpec(wire="DioceseAmount", scalar=Scalar.DECIMAL, nillable=True)
    )
    fq_comments: str | None = sif_field(
        spec=FieldSpec(wire="FQComments", scalar=Scalar.STRING, nillable=True)
    )


@dataclass(slots=True, kw_only=True, repr=False)
class FQReporting(SifModel):
    """SIF ``FQReporting``.

    The Financial Questionnaire being reported on.

    Attributes:
        commonwealth_id: Commonwealth identifier for this school/campus or entity being reported
            on.
        entity_name: Name of the Entity who this submission is for, if a School, it will be the
            SchoolName.
        entity_contact: Information on the Contact for the submission.
        fq_contextual_question_list: A list of Financial questions to set the context for the AG
            Collection.
        fq_item_list: A list of Financial Items being reported on for the AG Collection.
        ag_rule_list: A list of Rules associated with this submission.
    """

    commonwealth_id: str | None = sif_field(
        spec=FieldSpec(wire="CommonwealthId", scalar=Scalar.NORMALIZED_STRING, required=True)
    )
    entity_name: str | None = sif_field(
        spec=FieldSpec(wire="EntityName", scalar=Scalar.NORMALIZED_STRING, nillable=True)
    )
    entity_contact: EntityContactInfo | None = sif_field(
        spec=FieldSpec(wire="EntityContact", model=EntityContactInfo, required=True)
    )
    fq_contextual_question_list: list[FQContextualQuestion] | None = sif_field(
        spec=FieldSpec(
            wire="FQContextualQuestionList",
            model=FQContextualQuestion,
            item="FQContextualQuestion",
            nillable=True,
        )
    )
    fq_item_list: list[FQItem] | None = sif_field(
        spec=FieldSpec(wire="FQItemList", model=FQItem, item="FQItem", required=True)
    )
    ag_rule_list: list[AGRule] | None = sif_field(
        spec=FieldSpec(
            wire="AGRuleList", model=AGRule, item="AGRule", nillable=True, privacy=Privacy.HIGH
        )
    )


@dataclass(slots=True, kw_only=True, repr=False)
class StatsCohort(SifModel):
    """SIF ``StatsCohort``.

    The individual stats cohort.

    Attributes:
        stats_cohort_id: The locally-assigned identifier for this cohort. Generated by the
            school, this will be used by DESE as a reference for the payload. It will be used
            when identifying warnings and errors, if any, for a particular cohort.
        stats_indigenous_student_type: Student cohort type.
        cohort_gender: Collection cohorts are male, female or other.
        days_in_reference_period: Number of school days for the cohort in Semester 1 / Term 3
            (Cohort specific).Tested against expected norms, Warnings will be given for values
            at the extremes of the norm. Error is given if over the extreme end of the norm.
        possible_school_days: Sum of days all students in the cohort are enrolled during the
            reference period. Refers to full-time students only in each Cohort. This field must
            not contain decimal points and must not be comma delimited.
        attendance_days: Sum of attendance days for all students in the cohort during the
            reference period. Must be less than or equal to the number of Possible School Days.
            Can include partial attendance days. The field must not be comma delimited.
        attendance_less90_percent: Count of full-time students in the cohort who attended school
            less than 90% of possible school days in the reference period. Number of students
            where (Attendance days ÷ Possible School Days) × 100 LT 90. The number must not be
            comma delimited
        attendance_gte90_percent: Count of full-time students in the cohort who attended school
            for 90% or more of the possible school days in the reference period. Number of
            students where (Attendance days ÷ Possible School Days) × 100 ≥ 90. The field must
            not be comma delimited.
        possible_school_days_gt90_percent_attendance: Sum of days enrolled for Students in the
            cohort with attendance rates of 90% or more. A subset of ‘Possible School Days’ used
            to calculate Full-time equivalent estimate. This field must not contain decimal
            points and must not be comma delimited.
    """

    stats_cohort_id: str | None = sif_field(
        spec=FieldSpec(wire="StatsCohortId", scalar=Scalar.NORMALIZED_STRING, required=True)
    )
    stats_indigenous_student_type: codes.StatsCohortStatsIndigenousStudentType | str | None = (
        sif_field(
            spec=FieldSpec(
                wire="StatsIndigenousStudentType",
                scalar=Scalar.TOKEN,
                code=codes.StatsCohortStatsIndigenousStudentType,
                required=True,
            )
        )
    )
    cohort_gender: codes.StatsCohortCohortGender | str | None = sif_field(
        spec=FieldSpec(
            wire="CohortGender",
            scalar=Scalar.TOKEN,
            code=codes.StatsCohortCohortGender,
            required=True,
        )
    )
    days_in_reference_period: int | None = sif_field(
        spec=FieldSpec(wire="DaysInReferencePeriod", scalar=Scalar.UNSIGNED_INT, required=True)
    )
    possible_school_days: int | None = sif_field(
        spec=FieldSpec(wire="PossibleSchoolDays", scalar=Scalar.UNSIGNED_INT, required=True)
    )
    attendance_days: str | None = sif_field(
        spec=FieldSpec(
            wire="AttendanceDays",
            scalar=Scalar.TOKEN,
            pattern="[0-9]+|[0-9]+\\.[0-9][0-9]?",
            required=True,
        )
    )
    attendance_less90_percent: int | None = sif_field(
        spec=FieldSpec(wire="AttendanceLess90Percent", scalar=Scalar.UNSIGNED_INT, required=True)
    )
    attendance_gte90_percent: int | None = sif_field(
        spec=FieldSpec(wire="AttendanceGTE90Percent", scalar=Scalar.UNSIGNED_INT, required=True)
    )
    possible_school_days_gt90_percent_attendance: int | None = sif_field(
        spec=FieldSpec(
            wire="PossibleSchoolDaysGT90PercentAttendance",
            scalar=Scalar.UNSIGNED_INT,
            required=True,
        )
    )


@dataclass(slots=True, kw_only=True, repr=False)
class StatsCohortYearLevel(SifModel):
    """SIF ``StatsCohortYearLevel``.

    The Stats Year Level being reported on.

    Attributes:
        cohort_year_level: The year level of the students represented by this cohort.
        stats_cohort_list: A list of Stats Cohorts for the YearLevel.
    """

    cohort_year_level: YearLevel | None = sif_field(
        spec=FieldSpec(wire="CohortYearLevel", model=YearLevel, required=True)
    )
    stats_cohort_list: list[StatsCohort] | None = sif_field(
        spec=FieldSpec(
            wire="StatsCohortList",
            model=StatsCohort,
            item="StatsCohort",
            items_required=True,
            required=True,
        )
    )


@dataclass(slots=True, kw_only=True, repr=False)
class StudentAttendanceCollectionReporting(SifModel):
    """SIF ``StudentAttendanceCollectionReporting``.

    The StudentAttendanceCollection being reported on.

    Attributes:
        commonwealth_id: Commonwealth identifier for this school/campus or entity being reported
            on.
        entity_name: Name of the Entity who this submission is for, if a School, it will be the
            SchoolName.
        entity_contact: Information on the Contact for the submission.
        stats_cohort_year_level_list: A list of co-horts being reported on for this collection.
    """

    commonwealth_id: str | None = sif_field(
        spec=FieldSpec(wire="CommonwealthId", scalar=Scalar.NORMALIZED_STRING, required=True)
    )
    entity_name: str | None = sif_field(
        spec=FieldSpec(wire="EntityName", scalar=Scalar.NORMALIZED_STRING, nillable=True)
    )
    entity_contact: EntityContactInfo | None = sif_field(
        spec=FieldSpec(wire="EntityContact", model=EntityContactInfo, required=True)
    )
    stats_cohort_year_level_list: list[StatsCohortYearLevel] | None = sif_field(
        spec=FieldSpec(
            wire="StatsCohortYearLevelList",
            model=StatsCohortYearLevel,
            item="StatsCohortYearLevel",
            items_required=True,
            nillable=True,
        )
    )


@dataclass(slots=True, kw_only=True, repr=False)
class ScoreDescription(SifModel):
    """SIF ``ScoreDescription``.

    Attributes:
        score_value: Score point: Individual maximum score value that a student can achieve
            under the current rubric.
        descriptor: Descriptor of Writing Rubric
    """

    score_value: Decimal | None = sif_field(
        spec=FieldSpec(wire="ScoreValue", scalar=Scalar.DECIMAL, required=True)
    )
    descriptor: str | None = sif_field(
        spec=FieldSpec(wire="Descriptor", scalar=Scalar.NORMALIZED_STRING, nillable=True)
    )


@dataclass(slots=True, kw_only=True, repr=False)
class Score(SifModel):
    """SIF ``Score``.

    .

    Attributes:
        max_score_value: Total maximum score value that a student can achieve under the current
            rubric.
        score_description_list: List of score descriptions.
    """

    max_score_value: Decimal | None = sif_field(
        spec=FieldSpec(wire="MaxScoreValue", scalar=Scalar.DECIMAL, required=True)
    )
    score_description_list: list[ScoreDescription] | None = sif_field(
        spec=FieldSpec(
            wire="ScoreDescriptionList",
            model=ScoreDescription,
            item="ScoreDescription",
            required=True,
        )
    )


@dataclass(slots=True, kw_only=True, repr=False)
class GenericRubric(SifModel):
    """SIF ``GenericRubric``.

    Attributes:
        rubric_type: Category that rubric is scoring for.
        score_list: Category that rubric is scoring for.
        descriptor: Descriptor of Score Point of the Rubric.
    """

    rubric_type: str | None = sif_field(
        spec=FieldSpec(wire="RubricType", scalar=Scalar.NORMALIZED_STRING, required=True)
    )
    score_list: list[Score] | None = sif_field(
        spec=FieldSpec(wire="ScoreList", model=Score, item="Score", required=True)
    )
    descriptor: str | None = sif_field(
        spec=FieldSpec(wire="Descriptor", scalar=Scalar.NORMALIZED_STRING, nillable=True)
    )


@dataclass(slots=True, kw_only=True, repr=False)
class LearningStandard(SifModel):
    """SIF ``LearningStandard``.

    Attributes:
        learning_standard_item_ref_id: GUID of a LearningStandardItem object, presenting the
            learning standard as part of a well-defined hierarchy (which a client would need to
            recover and reconstruct).
        learning_standard_url: URL allocated to the learning standard (e.g. in the Machine
            Readable Australian Curriculum).
        learning_standard_local_id: A local identifier or code allocated to the learning
            standard. Does not pre-suppose a machine readable representation of the framework
            that the learning standard is part of.
    """

    learning_standard_item_ref_id: str | None = sif_field(
        spec=FieldSpec(
            wire="LearningStandardItemRefId",
            scalar=Scalar.TOKEN,
            pattern="[a-fA-F0-9]{8}-[a-fA-F0-9]{4}-[a-fA-F0-9]{4}-[a-fA-F0-9]{4}-[a-fA-F0-9]{12}",
            nillable=True,
        )
    )
    learning_standard_url: str | None = sif_field(
        spec=FieldSpec(wire="LearningStandardURL", scalar=Scalar.TOKEN, nillable=True)
    )
    learning_standard_local_id: str | None = sif_field(
        spec=FieldSpec(
            wire="LearningStandardLocalId", scalar=Scalar.NORMALIZED_STRING, nillable=True
        )
    )


@dataclass(slots=True, kw_only=True, repr=False)
class NAPSubscore(SifModel):
    """SIF ``NAPSubscore``.

    Attributes:
        subscore_type: Subscoring category, under which student receives a mark contributing to
            the total mark.
        subscore_value: Student's mark received for this particular subscoring category.
    """

    subscore_type: str | None = sif_field(
        spec=FieldSpec(wire="SubscoreType", scalar=Scalar.NORMALIZED_STRING, required=True)
    )
    subscore_value: Decimal | None = sif_field(
        spec=FieldSpec(wire="SubscoreValue", scalar=Scalar.DECIMAL, required=True)
    )


@dataclass(slots=True, kw_only=True, repr=False)
class ValidLetterMark(SifModel):
    """SIF ``ValidLetterMark``.

    Definition of a valid Letter Mark

    Attributes:
        code: String representing the actual Mark that would appear on the report card (e.g.,
            "A+", "I", "100").
        numeric_equivalent: Numeric equivalent for the Mark (e.g., 100, 4.0).
        description: The description for this code. (e.g. "Excellent", "Participates in Class",
            "Incomplete", etc...).
    """

    code: str | None = sif_field(spec=FieldSpec(wire="Code", scalar=Scalar.TOKEN, required=True))
    numeric_equivalent: Decimal | None = sif_field(
        spec=FieldSpec(wire="NumericEquivalent", scalar=Scalar.DECIMAL, nillable=True)
    )
    description: str | None = sif_field(
        spec=FieldSpec(wire="Description", scalar=Scalar.STRING, nillable=True)
    )


@dataclass(slots=True, kw_only=True, repr=False)
class Marker(SifModel):
    """SIF ``Marker``.

    A staff member, (or members), who were involved with the grading of the student, or who was
    responsible for any associated teacher judgement and their associated role. Must be a
    current member of staff.

    Attributes:
        staff_personal_ref_id: The RefId of the staff member involved in the marking.
        role: The role the staff member played in grading the student.
    """

    staff_personal_ref_id: str | None = sif_field(
        spec=FieldSpec(wire="StaffPersonalRefId", scalar=Scalar.STRING, nillable=True)
    )
    role: str | None = sif_field(spec=FieldSpec(wire="Role", scalar=Scalar.STRING, nillable=True))


@dataclass(slots=True, kw_only=True, repr=False)
class ACStrandSubjectArea(SifModel):
    """SIF ``ACStrandSubjectArea``.

    Subject matter of a student's study as codified under the Australian Curriculum.

    Attributes:
        ac_strand: Subject matter.
        subject_area: Subject matter.
    """

    ac_strand: codes.ACStrand | str | None = sif_field(
        spec=FieldSpec(wire="ACStrand", scalar=Scalar.TOKEN, code=codes.ACStrand, required=True)
    )
    subject_area: SubjectArea | None = sif_field(
        spec=FieldSpec(wire="SubjectArea", model=SubjectArea, nillable=True)
    )


@dataclass(slots=True, kw_only=True, repr=False)
class AssignmentScore(SifModel):
    """SIF ``AssignmentScore``.

    Attributes:
        grading_assignment_score_ref_id: GUID of a Grading assignment score included in this
            grade.
        weight: Weight of the assignment to the overall assessment grade.
    """

    grading_assignment_score_ref_id: str | None = sif_field(
        spec=FieldSpec(
            wire="GradingAssignmentScoreRefId",
            scalar=Scalar.TOKEN,
            pattern="[a-fA-F0-9]{8}-[a-fA-F0-9]{4}-[a-fA-F0-9]{4}-[a-fA-F0-9]{4}-[a-fA-F0-9]{12}",
            nillable=True,
        )
    )
    weight: Decimal | None = sif_field(
        spec=FieldSpec(wire="Weight", scalar=Scalar.DECIMAL, nillable=True)
    )


@dataclass(slots=True, kw_only=True, repr=False)
class Grade(SifModel):
    """SIF ``Grade``.

    Overall Student Grade. At least one numeric, percentage or letter must be provided as
    defined in the fields below.

    Attributes:
        percentage: The grade percentage for this grade (0.00-100.00).
        numeric: The raw numeric value for this grade.
        letter: The letter grade value for this grade. If this is provided, the numeric value or
            percentage value must also be entered in order to provide a numeric value for the
            grade to be utilized in any computations.
        progress_level: Reporting of grade as Below Level/At Level/Above Level.
        narrative: The free form text narrative for this grade. Can incorporate teacher
            judgement.
        mark_info_ref_id: GUID of the MarkInfo Object that provides information about this
            grading.
    """

    percentage: Decimal | None = sif_field(
        spec=FieldSpec(
            wire="Percentage", scalar=Scalar.DECIMAL, minimum=0, maximum=100, nillable=True
        )
    )
    numeric: Decimal | None = sif_field(
        spec=FieldSpec(wire="Numeric", scalar=Scalar.DECIMAL, nillable=True)
    )
    letter: str | None = sif_field(
        spec=FieldSpec(wire="Letter", scalar=Scalar.TOKEN, nillable=True)
    )
    progress_level: codes.GradeProgressLevel | str | None = sif_field(
        spec=FieldSpec(
            wire="ProgressLevel", scalar=Scalar.TOKEN, code=codes.GradeProgressLevel, nillable=True
        )
    )
    narrative: str | None = sif_field(
        spec=FieldSpec(wire="Narrative", scalar=Scalar.STRING, nillable=True)
    )
    mark_info_ref_id: str | None = sif_field(
        spec=FieldSpec(
            wire="MarkInfoRefId",
            scalar=Scalar.TOKEN,
            pattern="[a-fA-F0-9]{8}-[a-fA-F0-9]{4}-[a-fA-F0-9]{4}-[a-fA-F0-9]{4}-[a-fA-F0-9]{12}",
            nillable=True,
        )
    )


@dataclass(slots=True, kw_only=True, repr=False)
class DebitOrCreditAmount(SifModel):
    """SIF ``DebitOrCreditAmount``.

    Gross amount to be billed, including any tax. Can be credit (e.g. for family credit notes,
    reimbursements, rebates).

    Attributes:
        currency: Currency code. Where omitted, defaults to implementation-defined local
            currency, typically
        type: SIF ``Type``.
        value: The text of the element.
    """

    currency: codes.ISO4217CurrencyNamesAndCodeElements | str | None = sif_field(
        spec=FieldSpec(
            wire="Currency",
            scalar=Scalar.TOKEN,
            code=codes.ISO4217CurrencyNamesAndCodeElements,
            kind=Kind.ATTRIBUTE,
        )
    )
    type: codes.DebitOrCreditAmountType | str | None = sif_field(
        spec=FieldSpec(
            wire="Type",
            scalar=Scalar.TOKEN,
            code=codes.DebitOrCreditAmountType,
            kind=Kind.ATTRIBUTE,
            required=True,
        )
    )
    value: Decimal | None = sif_field(
        spec=FieldSpec(wire="", scalar=Scalar.DECIMAL, kind=Kind.TEXT, required=True)
    )


@dataclass(slots=True, kw_only=True, repr=False)
class MonetaryAmount(SifModel):
    """SIF ``MonetaryAmount``.

    A monetary amount.

    Attributes:
        currency: Currency code. Where omitted, defaults to implementation-defined local
            currency, typically
        value: The text of the element.
    """

    currency: codes.ISO4217CurrencyNamesAndCodeElements | str | None = sif_field(
        spec=FieldSpec(
            wire="Currency",
            scalar=Scalar.TOKEN,
            code=codes.ISO4217CurrencyNamesAndCodeElements,
            kind=Kind.ATTRIBUTE,
        )
    )
    value: Decimal | None = sif_field(
        spec=FieldSpec(wire="", scalar=Scalar.DECIMAL, kind=Kind.TEXT, required=True)
    )


@dataclass(slots=True, kw_only=True, repr=False)
class ExpenseAccount(SifModel):
    """SIF ``ExpenseAccount``.

    Account that is to be charged for the item.

    Attributes:
        account_code: Account code charged to this item.
        amount: Amount charged to this account.
        financial_account_ref_id: Account being charged.
        accounting_period: Accounting period for the charge.
    """

    account_code: str | None = sif_field(
        spec=FieldSpec(wire="AccountCode", scalar=Scalar.TOKEN, required=True)
    )
    amount: MonetaryAmount | None = sif_field(
        spec=FieldSpec(wire="Amount", model=MonetaryAmount, required=True)
    )
    financial_account_ref_id: str | None = sif_field(
        spec=FieldSpec(
            wire="FinancialAccountRefId",
            scalar=Scalar.TOKEN,
            pattern="[a-fA-F0-9]{8}-[a-fA-F0-9]{4}-[a-fA-F0-9]{4}-[a-fA-F0-9]{4}-[a-fA-F0-9]{12}",
            nillable=True,
        )
    )
    accounting_period: str | None = sif_field(
        spec=FieldSpec(wire="AccountingPeriod", scalar=Scalar.NORMALIZED_STRING, nillable=True)
    )


@dataclass(slots=True, kw_only=True, repr=False)
class PurchasingItem(SifModel):
    """SIF ``PurchasingItem``.

    Contains information about the item delivered.

    Attributes:
        item_number: Vendor item number.
        item_description: Description of the item.
        local_item_id: The Local Id of this purchasing item.
        quantity: Quantity delivered.
        unit_cost: Unit cost of the item.
        total_cost: Total cost of the item.
        quantity_delivered: Quantity delivered to date.
        cancelled_order: Indicates that the line item in the purchase order is a cancellation of
            a previous order, to prevent it from remaining outstanding. For example, if 10
            widgets have been ordered, and only 7 widgets have been delivered, a new purchase
            order can be issued for 3 widgets; enabling this flag indicates that the order for
            the remaining 3 widgets is to be cancelled.
        tax_rate: Rate of tax included in the billed amount for the item.
        expense_accounts: Account/s to be charged for the item
    """

    item_number: str | None = sif_field(
        spec=FieldSpec(wire="ItemNumber", scalar=Scalar.NORMALIZED_STRING, nillable=True)
    )
    item_description: str | None = sif_field(
        spec=FieldSpec(wire="ItemDescription", scalar=Scalar.NORMALIZED_STRING, required=True)
    )
    local_item_id: str | None = sif_field(
        spec=FieldSpec(
            wire="LocalItemId", scalar=Scalar.NORMALIZED_STRING, nillable=True, privacy=Privacy.LOW
        )
    )
    quantity: str | None = sif_field(
        spec=FieldSpec(wire="Quantity", scalar=Scalar.NORMALIZED_STRING, nillable=True)
    )
    unit_cost: MonetaryAmount | None = sif_field(
        spec=FieldSpec(wire="UnitCost", model=MonetaryAmount, nillable=True)
    )
    total_cost: MonetaryAmount | None = sif_field(
        spec=FieldSpec(wire="TotalCost", model=MonetaryAmount, nillable=True)
    )
    quantity_delivered: str | None = sif_field(
        spec=FieldSpec(wire="QuantityDelivered", scalar=Scalar.NORMALIZED_STRING, nillable=True)
    )
    cancelled_order: codes.YesOrNoCategory | str | None = sif_field(
        spec=FieldSpec(
            wire="CancelledOrder", scalar=Scalar.TOKEN, code=codes.YesOrNoCategory, nillable=True
        )
    )
    tax_rate: Decimal | None = sif_field(
        spec=FieldSpec(wire="TaxRate", scalar=Scalar.DECIMAL, nillable=True)
    )
    expense_accounts: list[ExpenseAccount] | None = sif_field(
        spec=FieldSpec(
            wire="ExpenseAccounts", model=ExpenseAccount, item="ExpenseAccount", nillable=True
        )
    )


@dataclass(slots=True, kw_only=True, repr=False)
class JournalAdjustment(SifModel):
    """SIF ``JournalAdjustment``.

    Details of the Journal Adjustment. There must be an originating transaction for this to be
    used.

    Attributes:
        debit_financial_account_ref_id: RefId of account to debit.
        credit_financial_account_ref_id: RefId of account to credit.
        debit_account_code: Account to debit.
        credit_account_code: Account to credit.
        gst_code_original: Original GST code for journal transfer (if required).
        gst_code_replacement: Replacement GST code for journal transfer (if required).
        line_adjustment_amount: Amount to transfer between the two accounts.
    """

    debit_financial_account_ref_id: str | None = sif_field(
        spec=FieldSpec(
            wire="DebitFinancialAccountRefId",
            scalar=Scalar.TOKEN,
            pattern="[a-fA-F0-9]{8}-[a-fA-F0-9]{4}-[a-fA-F0-9]{4}-[a-fA-F0-9]{4}-[a-fA-F0-9]{12}",
            nillable=True,
            privacy=Privacy.HIGH,
        )
    )
    credit_financial_account_ref_id: str | None = sif_field(
        spec=FieldSpec(
            wire="CreditFinancialAccountRefId",
            scalar=Scalar.TOKEN,
            pattern="[a-fA-F0-9]{8}-[a-fA-F0-9]{4}-[a-fA-F0-9]{4}-[a-fA-F0-9]{4}-[a-fA-F0-9]{12}",
            nillable=True,
            privacy=Privacy.HIGH,
        )
    )
    debit_account_code: str | None = sif_field(
        spec=FieldSpec(
            wire="DebitAccountCode", scalar=Scalar.TOKEN, nillable=True, privacy=Privacy.HIGH
        )
    )
    credit_account_code: str | None = sif_field(
        spec=FieldSpec(
            wire="CreditAccountCode", scalar=Scalar.TOKEN, nillable=True, privacy=Privacy.HIGH
        )
    )
    gst_code_original: str | None = sif_field(
        spec=FieldSpec(
            wire="GSTCodeOriginal",
            scalar=Scalar.NORMALIZED_STRING,
            nillable=True,
            privacy=Privacy.HIGH,
        )
    )
    gst_code_replacement: str | None = sif_field(
        spec=FieldSpec(
            wire="GSTCodeReplacement",
            scalar=Scalar.NORMALIZED_STRING,
            nillable=True,
            privacy=Privacy.HIGH,
        )
    )
    line_adjustment_amount: MonetaryAmount | None = sif_field(
        spec=FieldSpec(
            wire="LineAdjustmentAmount", model=MonetaryAmount, required=True, privacy=Privacy.HIGH
        )
    )


@dataclass(slots=True, kw_only=True, repr=False)
class PaymentReceiptLine(SifModel):
    """SIF ``PaymentReceiptLine``.

    Reference information associated with this payment line.

    Attributes:
        invoice_ref_id: A pointer back to the Invoice object corresponding to this payment. Is
            omitted for general ledger transactions, creditor receipts and debtor payments.
        local_id: The Local Id of the invoice associated with the payment.
        local_payment_receipt_line_id: The Local Id of the Payment Receipt Line.
        transaction_amount: Line amount.
        financial_account_ref_id: Financial Account link via RefId.
        account_code: Account code charged to this item.
        transaction_description: Description of the transaction line.
        tax_rate: Rate of tax included in the billed line amount.
        tax_amount: Amount of tax included in the billed line amount.
    """

    invoice_ref_id: str | None = sif_field(
        spec=FieldSpec(
            wire="InvoiceRefId",
            scalar=Scalar.TOKEN,
            pattern="[a-fA-F0-9]{8}-[a-fA-F0-9]{4}-[a-fA-F0-9]{4}-[a-fA-F0-9]{4}-[a-fA-F0-9]{12}",
            nillable=True,
            privacy=Privacy.HIGH,
        )
    )
    local_id: str | None = sif_field(
        spec=FieldSpec(
            wire="LocalId", scalar=Scalar.NORMALIZED_STRING, nillable=True, privacy=Privacy.LOW
        )
    )
    local_payment_receipt_line_id: str | None = sif_field(
        spec=FieldSpec(
            wire="LocalPaymentReceiptLineId", scalar=Scalar.NORMALIZED_STRING, nillable=True
        )
    )
    transaction_amount: DebitOrCreditAmount | None = sif_field(
        spec=FieldSpec(wire="TransactionAmount", model=DebitOrCreditAmount, required=True)
    )
    financial_account_ref_id: str | None = sif_field(
        spec=FieldSpec(
            wire="FinancialAccountRefId",
            scalar=Scalar.TOKEN,
            pattern="[a-fA-F0-9]{8}-[a-fA-F0-9]{4}-[a-fA-F0-9]{4}-[a-fA-F0-9]{4}-[a-fA-F0-9]{12}",
            nillable=True,
        )
    )
    account_code: str | None = sif_field(
        spec=FieldSpec(wire="AccountCode", scalar=Scalar.TOKEN, nillable=True)
    )
    transaction_description: str | None = sif_field(
        spec=FieldSpec(
            wire="TransactionDescription",
            scalar=Scalar.NORMALIZED_STRING,
            nillable=True,
            privacy=Privacy.HIGH,
        )
    )
    tax_rate: Decimal | None = sif_field(
        spec=FieldSpec(wire="TaxRate", scalar=Scalar.DECIMAL, nillable=True, privacy=Privacy.HIGH)
    )
    tax_amount: MonetaryAmount | None = sif_field(
        spec=FieldSpec(wire="TaxAmount", model=MonetaryAmount, nillable=True, privacy=Privacy.HIGH)
    )


@dataclass(slots=True, kw_only=True, repr=False)
class Contact(SifModel):
    """SIF ``Contact``.

    Contains contact information about a resource author.

    Attributes:
        name: Name of contact person. Use the generic element Name.
        address: Address of organization or company.
        phone_number: Phone number of organization or company.
        email: The email of the organization or company.
    """

    name: Name | None = sif_field(spec=FieldSpec(wire="Name", model=Name, nillable=True))
    address: Address | None = sif_field(
        spec=FieldSpec(wire="Address", model=Address, nillable=True)
    )
    phone_number: PhoneNumber | None = sif_field(
        spec=FieldSpec(wire="PhoneNumber", model=PhoneNumber, nillable=True)
    )
    email: Email | None = sif_field(spec=FieldSpec(wire="Email", model=Email, nillable=True))


@dataclass(slots=True, kw_only=True, repr=False)
class LearningResourceLocation(SifModel):
    """SIF ``LearningResourceLocation``.

    Description of location of resource, i.e. location in library or URL, community resource,
    outside resource supplier.

    Attributes:
        reference_type: A qualifying attribute for the Location payload. If ReferenceType is
            "URI", the payload contains a web address where the resource can be found.
        value: The text of the element.
    """

    reference_type: str | None = sif_field(
        spec=FieldSpec(
            wire="ReferenceType",
            scalar=Scalar.TOKEN,
            kind=Kind.ATTRIBUTE,
            required=True,
            privacy=Privacy.LOW,
        )
    )
    value: str | None = sif_field(
        spec=FieldSpec(wire="", scalar=Scalar.STRING, kind=Kind.TEXT, required=True)
    )


@dataclass(slots=True, kw_only=True, repr=False)
class Approval(SifModel):
    """SIF ``Approval``.

    A sub-element containing an authorization to use this resource. For example, this resource
    may be included as part of the district's standard curriculum model.

    Attributes:
        organization: Name of agency that approved use of resource.
        date: Date resource was approved.
    """

    organization: str | None = sif_field(
        spec=FieldSpec(wire="Organization", scalar=Scalar.NORMALIZED_STRING, required=True)
    )
    date: dt.date | None = sif_field(spec=FieldSpec(wire="Date", scalar=Scalar.DATE, required=True))


@dataclass(slots=True, kw_only=True, repr=False)
class Evaluation(SifModel):
    """SIF ``Evaluation``.

    Evaluation/review of resource.

    Attributes:
        ref_id: GUID assigned to an evaluation.
        description: Description of evaluation of resource.
        date: Date evaluation was performed
        name: Name of individual who submitted evaluation.
    """

    ref_id: str | None = sif_field(
        spec=FieldSpec(
            wire="RefId",
            scalar=Scalar.TOKEN,
            pattern="[a-fA-F0-9]{8}-[a-fA-F0-9]{4}-[a-fA-F0-9]{4}-[a-fA-F0-9]{4}-[a-fA-F0-9]{12}",
            kind=Kind.ATTRIBUTE,
            required=True,
        )
    )
    description: str | None = sif_field(
        spec=FieldSpec(wire="Description", scalar=Scalar.STRING, nillable=True)
    )
    date: dt.date | None = sif_field(spec=FieldSpec(wire="Date", scalar=Scalar.DATE, nillable=True))
    name: Name | None = sif_field(spec=FieldSpec(wire="Name", model=Name, nillable=True))


@dataclass(slots=True, kw_only=True, repr=False)
class AssociatedObject(SifModel):
    """SIF ``AssociatedObject``.

    Reference from component to associated elements within another SIF object.

    Attributes:
        sif_ref_object: Attribute that identifies the type of SIF object being referenced.
        value: The text of the element.
    """

    sif_ref_object: str | None = sif_field(
        spec=FieldSpec(
            wire="SIF_RefObject",
            scalar=Scalar.TOKEN,
            max_length=64,
            kind=Kind.ATTRIBUTE,
            required=True,
        )
    )
    value: str | None = sif_field(
        spec=FieldSpec(
            wire="",
            scalar=Scalar.TOKEN,
            pattern="[a-fA-F0-9]{8}-[a-fA-F0-9]{4}-[a-fA-F0-9]{4}-[a-fA-F0-9]{4}-[a-fA-F0-9]{12}",
            kind=Kind.TEXT,
            required=True,
        )
    )


@dataclass(slots=True, kw_only=True, repr=False)
class Component(SifModel):
    """SIF ``Component``.

    A lesson or activity-sized portion of a resource.

    Attributes:
        name: Name of learning resource component within the resource, i.e. "Chapter 1, Section
            4."
        reference: Description of where ResourceComponent is located within resource or in
            general, i.e. "Section 4, pages 32-38," or URL string, or whatever locator is
            appropriate for media.
        description: Description of ResourceComponent, i.e. "Discover how changing the scale of
            a map can either increase or decrease the level of detail you see."
        strategies: Teaching/learning strategies used in the learning resource.
        associated_objects: References from component to associated elements within another SIF
            object.
    """

    name: str | None = sif_field(
        spec=FieldSpec(wire="Name", scalar=Scalar.NORMALIZED_STRING, required=True)
    )
    reference: str | None = sif_field(
        spec=FieldSpec(wire="Reference", scalar=Scalar.STRING, required=True)
    )
    description: str | None = sif_field(
        spec=FieldSpec(wire="Description", scalar=Scalar.STRING, nillable=True)
    )
    strategies: list[str] | None = sif_field(
        spec=FieldSpec(wire="Strategies", scalar=Scalar.STRING, item="Strategy", nillable=True)
    )
    associated_objects: list[AssociatedObject] | None = sif_field(
        spec=FieldSpec(
            wire="AssociatedObjects", model=AssociatedObject, item="AssociatedObject", nillable=True
        )
    )


@dataclass(slots=True, kw_only=True, repr=False)
class XMLData(SifModel):
    """SIF ``XMLData``.

    Attributes:
        description: Contains an optional description of the content or a processing hint with
            regard to its structure (e.g. named standard, file layout or XSD). Contents may be
            mandated in instances of this type, or types that follow the
            AbstractContentPackageType pattern.
        content: One XML element of any kind, with its own namespace declarations.
    """

    description: str | None = sif_field(
        spec=FieldSpec(wire="Description", scalar=Scalar.TOKEN, kind=Kind.ATTRIBUTE)
    )
    content: str | None = sif_field(
        spec=FieldSpec(
            wire="", scalar=Scalar.STRING, kind=Kind.MIXED, required=True, single_element=True
        )
    )


@dataclass(slots=True, kw_only=True, repr=False)
class TextData(SifModel):
    """SIF ``TextData``.

    Contains arbitrary text, encoded in UTF-8.

    Attributes:
        mime_type: Optional MIME type to specifically indicate the text type. Otherwise
            text/plain can be assumed.
        file_name: Optional file name to indicate the file from which the content originated, or
            to suggest a name to use when saving the content.
        description: Contains an optional description of the content or a processing hint with
            regard to its structure (e.g. named standard, file layout or XSD). Contents may be
            mandated in instances of this type, or types that follow the
            AbstractContentPackageType pattern.
        value: The text of the element.
    """

    mime_type: str | None = sif_field(
        spec=FieldSpec(wire="MIMEType", scalar=Scalar.TOKEN, kind=Kind.ATTRIBUTE)
    )
    file_name: str | None = sif_field(
        spec=FieldSpec(wire="FileName", scalar=Scalar.TOKEN, kind=Kind.ATTRIBUTE)
    )
    description: str | None = sif_field(
        spec=FieldSpec(wire="Description", scalar=Scalar.TOKEN, kind=Kind.ATTRIBUTE)
    )
    value: str | None = sif_field(
        spec=FieldSpec(wire="", scalar=Scalar.STRING, kind=Kind.TEXT, required=True)
    )


@dataclass(slots=True, kw_only=True, repr=False)
class BinaryData(SifModel):
    """SIF ``BinaryData``.

    Contains the base64Binary encoding of binary or text data not encoded in UTF-8.

    Attributes:
        mime_type: MIME type to indicate the content type.
        file_name: Optional file name to indicate the file from which the content originated, or
            to suggest a name to use when saving the content.
        description: Contains an optional description of the content or a processing hint with
            regard to its structure (e.g. named standard, file layout or XSD). Contents may be
            mandated in instances of this type, or types that follow the
            AbstractContentPackageType pattern.
        value: The text of the element.
    """

    mime_type: str | None = sif_field(
        spec=FieldSpec(wire="MIMEType", scalar=Scalar.TOKEN, kind=Kind.ATTRIBUTE, required=True)
    )
    file_name: str | None = sif_field(
        spec=FieldSpec(wire="FileName", scalar=Scalar.TOKEN, kind=Kind.ATTRIBUTE)
    )
    description: str | None = sif_field(
        spec=FieldSpec(wire="Description", scalar=Scalar.TOKEN, kind=Kind.ATTRIBUTE)
    )
    value: bytes | None = sif_field(
        spec=FieldSpec(wire="", scalar=Scalar.BASE64, kind=Kind.TEXT, required=True)
    )


@dataclass(slots=True, kw_only=True, repr=False)
class ReferenceData(SifModel):
    """SIF ``ReferenceData``.

    References external content via a URL.

    Attributes:
        mime_type: MIME type to indicate the content type to be expected when retrieving the
            external content.
        description: Contains an optional description of the content or a processing hint with
            regard to its structure (e.g. named standard, file layout or XSD). Contents may be
            mandated in instances of this type, or types that follow the
            AbstractContentPackageType pattern.
        url: Location of external content.
    """

    mime_type: str | None = sif_field(
        spec=FieldSpec(wire="MIMEType", scalar=Scalar.TOKEN, kind=Kind.ATTRIBUTE, required=True)
    )
    description: str | None = sif_field(
        spec=FieldSpec(wire="Description", scalar=Scalar.TOKEN, kind=Kind.ATTRIBUTE)
    )
    url: str | None = sif_field(spec=FieldSpec(wire="URL", scalar=Scalar.TOKEN, required=True))


@dataclass(slots=True, kw_only=True, repr=False)
class AbstractContentElement(SifModel):
    """SIF ``AbstractContentElement``.

    AbstractContentPackageType used as an element, omitting RefId, SIF_Metadata and
    SIF_ExtendedElements or as an object which includes RefId.

    Attributes:
        ref_id: The GUID of the Object
        xml_data: Contains an arbitrary XML element, encoded in UTF-8.
        text_data: Contains arbitrary text, encoded in UTF-8.
        binary_data: Contains the base64Binary encoding of binary or text data not encoded in
            UTF-8.
        reference: References external content via a URL.
    """

    ref_id: str | None = sif_field(
        spec=FieldSpec(
            wire="RefId",
            scalar=Scalar.TOKEN,
            pattern="[a-fA-F0-9]{8}-[a-fA-F0-9]{4}-[a-fA-F0-9]{4}-[a-fA-F0-9]{4}-[a-fA-F0-9]{12}",
            kind=Kind.ATTRIBUTE,
            privacy=Privacy.LOW,
        )
    )
    xml_data: XMLData | None = sif_field(spec=FieldSpec(wire="XMLData", model=XMLData, one_of=True))
    text_data: TextData | None = sif_field(
        spec=FieldSpec(wire="TextData", model=TextData, one_of=True)
    )
    binary_data: BinaryData | None = sif_field(
        spec=FieldSpec(wire="BinaryData", model=BinaryData, one_of=True)
    )
    reference: ReferenceData | None = sif_field(
        spec=FieldSpec(wire="Reference", model=ReferenceData, one_of=True)
    )


@dataclass(slots=True, kw_only=True, repr=False)
class CopyRightContainer(SifModel):
    """SIF ``CopyRightContainer``.

    Copyright for document.

    Attributes:
        date: Copyright date
        holder: Name of the copyright holder
    """

    date: dt.date | None = sif_field(spec=FieldSpec(wire="Date", scalar=Scalar.DATE, nillable=True))
    holder: str | None = sif_field(
        spec=FieldSpec(
            wire="Holder", scalar=Scalar.NORMALIZED_STRING, nillable=True, privacy=Privacy.LOW
        )
    )


@dataclass(slots=True, kw_only=True, repr=False)
class Resources(SifModel):
    """SIF ``Resources``.

    A GUID reference to a SIF LearningResource object that supports this activity

    Attributes:
        resource_type: Type of Resource.
        value: The text of the element.
    """

    resource_type: codes.ResourcesResourceType | str | None = sif_field(
        spec=FieldSpec(
            wire="ResourceType",
            scalar=Scalar.TOKEN,
            code=codes.ResourcesResourceType,
            kind=Kind.ATTRIBUTE,
            required=True,
        )
    )
    value: str | None = sif_field(
        spec=FieldSpec(
            wire="",
            scalar=Scalar.TOKEN,
            pattern="[a-fA-F0-9]{8}-[a-fA-F0-9]{4}-[a-fA-F0-9]{4}-[a-fA-F0-9]{4}-[a-fA-F0-9]{12}",
            kind=Kind.TEXT,
            required=True,
        )
    )


@dataclass(slots=True, kw_only=True, repr=False)
class StandardsSettingBody(SifModel):
    """SIF ``StandardsSettingBody``.

    The name of the state or organization that authored and manages updates to the curriculum
    document (i.e., ACARA, NSW DET).

    Attributes:
        country: The country of the standard setting body.
        state_province: The state or province of the standard setting body.
        setting_body_name: The text version of the organization's name.
    """

    country: codes.StandardAustralianClassificationOfCountriesSACC | str | None = sif_field(
        spec=FieldSpec(
            wire="Country",
            scalar=Scalar.TOKEN,
            code=codes.StandardAustralianClassificationOfCountriesSACC,
            nillable=True,
        )
    )
    state_province: codes.StateTerritoryCode | str | None = sif_field(
        spec=FieldSpec(
            wire="StateProvince",
            scalar=Scalar.TOKEN,
            code=codes.StateTerritoryCode,
            open_code=True,
            nillable=True,
        )
    )
    setting_body_name: str | None = sif_field(
        spec=FieldSpec(wire="SettingBodyName", scalar=Scalar.NORMALIZED_STRING, nillable=True)
    )


@dataclass(slots=True, kw_only=True, repr=False)
class StandardHierarchyLevel(SifModel):
    """SIF ``StandardHierarchyLevel``.

    Description of hierarchical level within standards tree.

    Attributes:
        number: Integer assigned to each hierarchical level within standards tree. The top level
            is "1".
        description: Used to describe what role this item is serving in the structure. Some
            documents describe their levels in terms of standard, strands, and topics. Others
            use standards, benchmarks, and indicators. In Australia, this is typically in terms
            of Course or Unit, Year Level, Outcomes. This attribute names the level of the item.
    """

    number: int | None = sif_field(
        spec=FieldSpec(wire="Number", scalar=Scalar.UNSIGNED_INT, required=True)
    )
    description: str | None = sif_field(
        spec=FieldSpec(wire="Description", scalar=Scalar.STRING, required=True)
    )


@dataclass(slots=True, kw_only=True, repr=False)
class StandardIdentifier(SifModel):
    """SIF ``StandardIdentifier``.

    This element describes the unique identifier for each LearningStandard.

    Attributes:
        year_created: This represents the year that this specific learning standard was created.
            This is important to indicate as standards are updated to reflect the appropriate
            year it was created. This would be assigned by and unique to the standard setting
            body.
        ac_strand_subject_area: This represents the subject or content area this curriculum item
            addresses. This would be assigned by and unique to the curriculum setting body.
        standard_number: This is the specific number of the standard. For example, if the
            subject is mathematics and this standard is Patterns, Functions and Algebra, this
            would be StandardNumber 1. This would be assigned by and unique to the standard
            setting body.
        year_levels: This represents the grade level(s) this specific learning standard will
            address. This may be addressed in different ways. Some states have a grade level
            that covers several grades and others have just one grade. This would be assigned by
            and unique to the standard setting body.
        benchmark: This is the next level within the hierarchy of the learning standard. For
            example, if the subject is mathematics and the standard is algebra, this would be
            the next delineation - Represent an unknown quantity as a variable using a symbol,
            including letters. This would be assigned by and unique to the standard setting
            body.
        year_level: This is the specific year level. This is to be utilized if the YearLevel
            covers several years. This would be assigned by and unique to the standard setting
            body.
        indicator_number: This would be the most granular level of the learning standard
            associated with the grade level. Following the same example, an indicator for
            Algebra YearLevel 5-7, the indicator for the benchmark above at Year 6 would be to
            Evaluate simple expressions by replacing variables with given values, and use
            formulas in problem-solving situations. This would be assigned by and unique to the
            standard setting body.
        alternate_identification_codes: This element is for an organization to utilize for an
            internal code. This may be used for an alignment schema or other purposes that are
            only internal for the organization.
        organization: Name of organization represented by the document, i.e., "National Council
            of Teachers of Mathematics (NCTM)," "NSW," "ACARA." This is the name of the
            organization that has this AlternateIdentificationCode. This should be a text field.
    """

    year_created: int | None = sif_field(
        spec=FieldSpec(wire="YearCreated", scalar=Scalar.G_YEAR, required=True)
    )
    ac_strand_subject_area: ACStrandSubjectArea | None = sif_field(
        spec=FieldSpec(wire="ACStrandSubjectArea", model=ACStrandSubjectArea, required=True)
    )
    standard_number: str | None = sif_field(
        spec=FieldSpec(wire="StandardNumber", scalar=Scalar.NORMALIZED_STRING, required=True)
    )
    year_levels: list[YearLevel] | None = sif_field(
        spec=FieldSpec(
            wire="YearLevels", model=YearLevel, item="YearLevel", items_required=True, required=True
        )
    )
    benchmark: str | None = sif_field(
        spec=FieldSpec(wire="Benchmark", scalar=Scalar.NORMALIZED_STRING, nillable=True)
    )
    year_level: YearLevel | None = sif_field(
        spec=FieldSpec(wire="YearLevel", model=YearLevel, nillable=True)
    )
    indicator_number: str | None = sif_field(
        spec=FieldSpec(wire="IndicatorNumber", scalar=Scalar.NORMALIZED_STRING, nillable=True)
    )
    alternate_identification_codes: list[str] | None = sif_field(
        spec=FieldSpec(
            wire="AlternateIdentificationCodes",
            scalar=Scalar.NORMALIZED_STRING,
            item="AlternateIdentificationCode",
            items_required=True,
            nillable=True,
        )
    )
    organization: str | None = sif_field(
        spec=FieldSpec(wire="Organization", scalar=Scalar.NORMALIZED_STRING, required=True)
    )


@dataclass(slots=True, kw_only=True, repr=False)
class RelatedLearningStandardItemRefId(SifModel):
    """SIF ``RelatedLearningStandardItemRefId``.

    A relationship between the current standard item and another standard item.

    Attributes:
        relationship_type: Type of the relationship between the current standard and the target
            standard. The value identifies the type of standard of the target item. The purpose
            of this information is to allow applications to sort/display these relationships in
            the appropriate context.
        value: The text of the element.
    """

    relationship_type: codes.LearningStandardItemRelationshipTypes | str | None = sif_field(
        spec=FieldSpec(
            wire="RelationshipType",
            scalar=Scalar.TOKEN,
            code=codes.LearningStandardItemRelationshipTypes,
            open_code=True,
            kind=Kind.ATTRIBUTE,
            required=True,
        )
    )
    value: str | None = sif_field(
        spec=FieldSpec(
            wire="",
            scalar=Scalar.TOKEN,
            pattern="[a-fA-F0-9]{8}-[a-fA-F0-9]{4}-[a-fA-F0-9]{4}-[a-fA-F0-9]{4}-[a-fA-F0-9]{12}",
            kind=Kind.TEXT,
            required=True,
        )
    )


@dataclass(slots=True, kw_only=True, repr=False)
class DomainBandsContainer(SifModel):
    """SIF ``DomainBandsContainer``.

    Container for the NAP Domain Bands - Upper and Lower

    Attributes:
        band1_lower: Lowest scaled score value for Band 1 in domain specified.
        band1_upper: Upper scaled score value for Band 1 in domain specified.
        band2_lower: Lowest scaled score value for Band 2 in domain specified.
        band2_upper: Upper scaled score value for Band 2 in domain specified.
        band3_lower: Lowest scaled score value for Band 3 in domain specified.
        band3_upper: Upper scaled score value for Band 3 in domain specified.
        band4_lower: Lowest scaled score value for Band 4 in domain specified.
        band4_upper: Upper scaled score value for Band 4 in domain specified.
        band5_lower: Lowest scaled score value for Band 5 in domain specified.
        band5_upper: Upper scaled score value for Band 5 in domain specified.
        band6_lower: Lowest scaled score value for Band 6 in domain specified.
        band6_upper: Upper scaled score value for Band 6 in domain specified.
        band7_lower: Lowest scaled score value for Band 7 in domain specified.
        band7_upper: Upper scaled score value for Band 7 in domain specified.
        band8_lower: Lowest scaled score value for Band 8 in domain specified.
        band8_upper: Upper scaled score value for Band 8 in domain specified.
        band9_lower: Lowest scaled score value for Band 9 in domain specified.
        band9_upper: Upper scaled score value for Band 9 in domain specified.
        band10_lower: Lowest scaled score value for Band 10 in domain specified.
        band10_upper: Upper scaled score value for Band 10 in domain specified.
    """

    band1_lower: Decimal | None = sif_field(
        spec=FieldSpec(wire="Band1Lower", scalar=Scalar.DECIMAL, required=True)
    )
    band1_upper: Decimal | None = sif_field(
        spec=FieldSpec(wire="Band1Upper", scalar=Scalar.DECIMAL, required=True)
    )
    band2_lower: Decimal | None = sif_field(
        spec=FieldSpec(wire="Band2Lower", scalar=Scalar.DECIMAL, required=True)
    )
    band2_upper: Decimal | None = sif_field(
        spec=FieldSpec(wire="Band2Upper", scalar=Scalar.DECIMAL, required=True)
    )
    band3_lower: Decimal | None = sif_field(
        spec=FieldSpec(wire="Band3Lower", scalar=Scalar.DECIMAL, required=True)
    )
    band3_upper: Decimal | None = sif_field(
        spec=FieldSpec(wire="Band3Upper", scalar=Scalar.DECIMAL, required=True)
    )
    band4_lower: Decimal | None = sif_field(
        spec=FieldSpec(wire="Band4Lower", scalar=Scalar.DECIMAL, required=True)
    )
    band4_upper: Decimal | None = sif_field(
        spec=FieldSpec(wire="Band4Upper", scalar=Scalar.DECIMAL, required=True)
    )
    band5_lower: Decimal | None = sif_field(
        spec=FieldSpec(wire="Band5Lower", scalar=Scalar.DECIMAL, required=True)
    )
    band5_upper: Decimal | None = sif_field(
        spec=FieldSpec(wire="Band5Upper", scalar=Scalar.DECIMAL, required=True)
    )
    band6_lower: Decimal | None = sif_field(
        spec=FieldSpec(wire="Band6Lower", scalar=Scalar.DECIMAL, required=True)
    )
    band6_upper: Decimal | None = sif_field(
        spec=FieldSpec(wire="Band6Upper", scalar=Scalar.DECIMAL, required=True)
    )
    band7_lower: Decimal | None = sif_field(
        spec=FieldSpec(wire="Band7Lower", scalar=Scalar.DECIMAL, required=True)
    )
    band7_upper: Decimal | None = sif_field(
        spec=FieldSpec(wire="Band7Upper", scalar=Scalar.DECIMAL, required=True)
    )
    band8_lower: Decimal | None = sif_field(
        spec=FieldSpec(wire="Band8Lower", scalar=Scalar.DECIMAL, required=True)
    )
    band8_upper: Decimal | None = sif_field(
        spec=FieldSpec(wire="Band8Upper", scalar=Scalar.DECIMAL, required=True)
    )
    band9_lower: Decimal | None = sif_field(
        spec=FieldSpec(wire="Band9Lower", scalar=Scalar.DECIMAL, required=True)
    )
    band9_upper: Decimal | None = sif_field(
        spec=FieldSpec(wire="Band9Upper", scalar=Scalar.DECIMAL, required=True)
    )
    band10_lower: Decimal | None = sif_field(
        spec=FieldSpec(wire="Band10Lower", scalar=Scalar.DECIMAL, required=True)
    )
    band10_upper: Decimal | None = sif_field(
        spec=FieldSpec(wire="Band10Upper", scalar=Scalar.DECIMAL, required=True)
    )


@dataclass(slots=True, kw_only=True, repr=False)
class DomainProficiencyContainer(SifModel):
    """SIF ``DomainProficiencyContainer``.

    Container for the NAP Proficiency Levels

    Attributes:
        level1_lower: Lowest scaled score value for Proficiency Level 1 in domain specified
            (place holder).
        level1_upper: Upper scaled score value for Proficiency Level 1 in domain specified
            (place holder).
        level2_lower: Lowest scaled score value for Proficiency Level 2 in domain specified
            (place holder).
        level2_upper: Upper scaled score value for Proficiency Level 2 in domain specified
            (place holder).
        level3_lower: Lowest scaled score value for Proficiency Level 3 in domain specified
            (place holder).
        level3_upper: Upper scaled score value for Proficiency Level 3 in domain specified
            (place holder).
        level4_lower: Lowest scaled score value for Proficiency Level 4 in domain specified
            (place holder).
        level4_upper: Upper scaled score value for Proficiency Level 4 in domain specified
            (place holder).
    """

    level1_lower: Decimal | None = sif_field(
        spec=FieldSpec(wire="Level1Lower", scalar=Scalar.DECIMAL, required=True)
    )
    level1_upper: Decimal | None = sif_field(
        spec=FieldSpec(wire="Level1Upper", scalar=Scalar.DECIMAL, required=True)
    )
    level2_lower: Decimal | None = sif_field(
        spec=FieldSpec(wire="Level2Lower", scalar=Scalar.DECIMAL, required=True)
    )
    level2_upper: Decimal | None = sif_field(
        spec=FieldSpec(wire="Level2Upper", scalar=Scalar.DECIMAL, required=True)
    )
    level3_lower: Decimal | None = sif_field(
        spec=FieldSpec(wire="Level3Lower", scalar=Scalar.DECIMAL, required=True)
    )
    level3_upper: Decimal | None = sif_field(
        spec=FieldSpec(wire="Level3Upper", scalar=Scalar.DECIMAL, required=True)
    )
    level4_lower: Decimal | None = sif_field(
        spec=FieldSpec(wire="Level4Lower", scalar=Scalar.DECIMAL, required=True)
    )
    level4_upper: Decimal | None = sif_field(
        spec=FieldSpec(wire="Level4Upper", scalar=Scalar.DECIMAL, required=True)
    )


@dataclass(slots=True, kw_only=True, repr=False)
class NAPTestContent(SifModel):
    """SIF ``NAPTestContent``.

    Contents of an assessment assigned in the context of NAP, targeted at a particular domain
    and year level.

    Attributes:
        nap_test_local_id: Local identifier of NAP test.
        test_name: Name of the NAP test.
        test_level: Values: 3,5,7,9. The test level that the student is registering for.
        test_type: Type of NAP Test assigned in the session
        domain: Domain of the NAP test. Values: Writing, Reading, Language Conventions -
            Spelling, Language Conventions - Grammar and Punctuation, Numeracy.
        test_year: Year that testing took place, e.g. 2017.
        stages_count: Number of branching stages in the test; 1 for a flat test.
        domain_bands: SIF ``DomainBands``.
        domain_proficiency: SIF ``DomainProficiency``.
    """

    nap_test_local_id: str | None = sif_field(
        spec=FieldSpec(wire="NAPTestLocalId", scalar=Scalar.NORMALIZED_STRING, required=True)
    )
    test_name: str | None = sif_field(
        spec=FieldSpec(wire="TestName", scalar=Scalar.NORMALIZED_STRING, required=True)
    )
    test_level: YearLevel | None = sif_field(
        spec=FieldSpec(wire="TestLevel", model=YearLevel, required=True)
    )
    test_type: codes.NAPTestType | str | None = sif_field(
        spec=FieldSpec(wire="TestType", scalar=Scalar.TOKEN, code=codes.NAPTestType, required=True)
    )
    domain: codes.NAPTestDomain | str | None = sif_field(
        spec=FieldSpec(wire="Domain", scalar=Scalar.TOKEN, code=codes.NAPTestDomain, required=True)
    )
    test_year: int | None = sif_field(
        spec=FieldSpec(wire="TestYear", scalar=Scalar.G_YEAR, required=True)
    )
    stages_count: int | None = sif_field(
        spec=FieldSpec(wire="StagesCount", scalar=Scalar.INT, required=True)
    )
    domain_bands: DomainBandsContainer | None = sif_field(
        spec=FieldSpec(wire="DomainBands", model=DomainBandsContainer, required=True)
    )
    domain_proficiency: DomainProficiencyContainer | None = sif_field(
        spec=FieldSpec(wire="DomainProficiency", model=DomainProficiencyContainer, required=True)
    )


@dataclass(slots=True, kw_only=True, repr=False)
class NAPTestletContent(SifModel):
    """SIF ``NAPTestletContent``.

    Contents of a Testlet in the context of NAP.

    Attributes:
        nap_testlet_local_id: Local identifier that identifies this NAP testlet.
        testlet_name: Testlet name allocated at test construction.
        node: Label of testlet used for testlet sequencing. Values: A,B,C,D,E,F,G.
        location_in_stage: Location of Testlet in stage.
        testlet_maximum_score: Weighted Maximum score that a student can achieve in this
            testlet.
    """

    nap_testlet_local_id: str | None = sif_field(
        spec=FieldSpec(wire="NAPTestletLocalId", scalar=Scalar.NORMALIZED_STRING, required=True)
    )
    testlet_name: str | None = sif_field(
        spec=FieldSpec(wire="TestletName", scalar=Scalar.NORMALIZED_STRING, nillable=True)
    )
    node: str | None = sif_field(spec=FieldSpec(wire="Node", scalar=Scalar.TOKEN, nillable=True))
    location_in_stage: int | None = sif_field(
        spec=FieldSpec(wire="LocationInStage", scalar=Scalar.INTEGER, nillable=True)
    )
    testlet_maximum_score: Decimal | None = sif_field(
        spec=FieldSpec(wire="TestletMaximumScore", scalar=Scalar.DECIMAL, required=True)
    )


@dataclass(slots=True, kw_only=True, repr=False)
class SubstituteItem(SifModel):
    """SIF ``SubstituteItem``.

    Attributes:
        substitute_item_ref_id: The GUID that identifies the test item.
        substitute_item_local_id: Local identifier of the test item.
        pnp_code_list: Adjustment code for which the substitute item is applicable.
    """

    substitute_item_ref_id: str | None = sif_field(
        spec=FieldSpec(
            wire="SubstituteItemRefId",
            scalar=Scalar.TOKEN,
            pattern="[a-fA-F0-9]{8}-[a-fA-F0-9]{4}-[a-fA-F0-9]{4}-[a-fA-F0-9]{4}-[a-fA-F0-9]{12}",
            required=True,
        )
    )
    substitute_item_local_id: str | None = sif_field(
        spec=FieldSpec(wire="SubstituteItemLocalId", scalar=Scalar.NORMALIZED_STRING, nillable=True)
    )
    pnp_code_list: list[codes.PNPCode | str] | None = sif_field(
        spec=FieldSpec(
            wire="PNPCodeList",
            scalar=Scalar.TOKEN,
            code=codes.PNPCode,
            item="PNPCode",
            required=True,
        )
    )


@dataclass(slots=True, kw_only=True, repr=False)
class Stimulus(SifModel):
    """SIF ``Stimulus``.

    Description of a trigger for a response in a NAP test.

    Attributes:
        stimulus_local_id: Item Identifier for Stimulus.
        text_genre: Genre for Reading Stimulus Text.
        text_type: Genre for Reading Stimulus Text.
        word_count: Word count for Reading Stimulus Text.
        text_descriptor: Text Descriptor.
        content: Link to Stimulus.
    """

    stimulus_local_id: str | None = sif_field(
        spec=FieldSpec(wire="StimulusLocalId", scalar=Scalar.NORMALIZED_STRING, required=True)
    )
    text_genre: str | None = sif_field(
        spec=FieldSpec(wire="TextGenre", scalar=Scalar.NORMALIZED_STRING, nillable=True)
    )
    text_type: str | None = sif_field(
        spec=FieldSpec(wire="TextType", scalar=Scalar.NORMALIZED_STRING, nillable=True)
    )
    word_count: int | None = sif_field(
        spec=FieldSpec(wire="WordCount", scalar=Scalar.INTEGER, nillable=True)
    )
    text_descriptor: str | None = sif_field(
        spec=FieldSpec(wire="TextDescriptor", scalar=Scalar.NORMALIZED_STRING, nillable=True)
    )
    content: str | None = sif_field(
        spec=FieldSpec(wire="Content", scalar=Scalar.TOKEN, required=True)
    )


@dataclass(slots=True, kw_only=True, repr=False)
class NAPWritingRubric(SifModel):
    """SIF ``NAPWritingRubric``.

    Attributes:
        rubric_type: Category that rubric is scoring for.
        score_list: Category that rubric is scoring for.
        descriptor: Descriptor of Score Point of Writing Rubric.
    """

    rubric_type: str | None = sif_field(
        spec=FieldSpec(wire="RubricType", scalar=Scalar.NORMALIZED_STRING, required=True)
    )
    score_list: list[Score] | None = sif_field(
        spec=FieldSpec(wire="ScoreList", model=Score, item="Score", required=True)
    )
    descriptor: str | None = sif_field(
        spec=FieldSpec(wire="Descriptor", scalar=Scalar.NORMALIZED_STRING, nillable=True)
    )


@dataclass(slots=True, kw_only=True, repr=False)
class NAPTestItemContent(SifModel):
    """SIF ``NAPTestItemContent``.

    Contents of a Test Item in the context of NAP.

    Attributes:
        nap_test_item_local_id: Local identifier of NAP test item.
        item_name: Name of NAP test item.
        item_type: Response type for the test item.
        subdomain: Subdomain descriptor for the test item.
        writing_genre: Genre of writing for the test item. Values: Narrative, Persuasive.
        item_descriptor: Description of the test item.
        released_status: Whether the test item has been publicly released.
        marking_type: Method used to mark the test item. Values: AS Auto Scoring, MM Manual
            Marking, AES Auto Essay Scoring.
        multiple_choice_option_count: For multiple choice and multiple choices questions, the
            number of questions.
        correct_answer: Τhe correct answer to the test item.
        maximum_score: Full marks allocated for correct response.
        item_difficulty: Item difficulty on same scale as Student Scaled Score.
        item_difficulty_logit5: Item difficulty in logits at 0.5 probability.
        item_difficulty_logit62: Item difficulty in logits at 0.62 probability.
        item_difficulty_logit5_se: Standard Error for item difficulty in logits at 0.5
            probability.
        item_difficulty_logit62_se: Standard Error for item difficulty in logits at 0.62
            probability.
        item_proficiency_band: The item proficiency band. Uses the same classification as
            Student Scaled Score.
        item_proficiency_level: The item proficiency level. Uses the same classification as
            Student Scaled Score.
        exemplar_url: The publicly accessible location of an exemplar for the test item. Used if
            the test item itself has not been published.
        item_substituted_for_list: List of the RefId of the main item(s) for which this is a
            Substitute item.
        content_description_list: A list of Content descriptions in the Australian Curriculum
            that is relevant to the test item.
        stimulus_list: List of Stimuli.
        nap_writing_rubric_list: Writing Rubric List.
    """

    nap_test_item_local_id: str | None = sif_field(
        spec=FieldSpec(wire="NAPTestItemLocalId", scalar=Scalar.NORMALIZED_STRING, required=True)
    )
    item_name: str | None = sif_field(
        spec=FieldSpec(wire="ItemName", scalar=Scalar.NORMALIZED_STRING, required=True)
    )
    item_type: codes.NAPTestItemType | str | None = sif_field(
        spec=FieldSpec(
            wire="ItemType", scalar=Scalar.TOKEN, code=codes.NAPTestItemType, required=True
        )
    )
    subdomain: str | None = sif_field(
        spec=FieldSpec(wire="Subdomain", scalar=Scalar.NORMALIZED_STRING, required=True)
    )
    writing_genre: codes.NAPWritingGenre | str | None = sif_field(
        spec=FieldSpec(
            wire="WritingGenre", scalar=Scalar.TOKEN, code=codes.NAPWritingGenre, nillable=True
        )
    )
    item_descriptor: str | None = sif_field(
        spec=FieldSpec(wire="ItemDescriptor", scalar=Scalar.NORMALIZED_STRING, required=True)
    )
    released_status: bool | None = sif_field(
        spec=FieldSpec(wire="ReleasedStatus", scalar=Scalar.BOOLEAN, required=True)
    )
    marking_type: codes.NAPTestItemMarkingType | str | None = sif_field(
        spec=FieldSpec(
            wire="MarkingType",
            scalar=Scalar.TOKEN,
            code=codes.NAPTestItemMarkingType,
            required=True,
        )
    )
    multiple_choice_option_count: int | None = sif_field(
        spec=FieldSpec(wire="MultipleChoiceOptionCount", scalar=Scalar.INT, nillable=True)
    )
    correct_answer: str | None = sif_field(
        spec=FieldSpec(wire="CorrectAnswer", scalar=Scalar.NORMALIZED_STRING, nillable=True)
    )
    maximum_score: Decimal | None = sif_field(
        spec=FieldSpec(wire="MaximumScore", scalar=Scalar.DECIMAL, required=True)
    )
    item_difficulty: Decimal | None = sif_field(
        spec=FieldSpec(wire="ItemDifficulty", scalar=Scalar.DECIMAL, required=True)
    )
    item_difficulty_logit5: Decimal | None = sif_field(
        spec=FieldSpec(wire="ItemDifficultyLogit5", scalar=Scalar.DECIMAL, required=True)
    )
    item_difficulty_logit62: Decimal | None = sif_field(
        spec=FieldSpec(wire="ItemDifficultyLogit62", scalar=Scalar.DECIMAL, required=True)
    )
    item_difficulty_logit5_se: Decimal | None = sif_field(
        spec=FieldSpec(wire="ItemDifficultyLogit5SE", scalar=Scalar.DECIMAL, required=True)
    )
    item_difficulty_logit62_se: Decimal | None = sif_field(
        spec=FieldSpec(wire="ItemDifficultyLogit62SE", scalar=Scalar.DECIMAL, required=True)
    )
    item_proficiency_band: int | None = sif_field(
        spec=FieldSpec(wire="ItemProficiencyBand", scalar=Scalar.INTEGER, required=True)
    )
    item_proficiency_level: str | None = sif_field(
        spec=FieldSpec(wire="ItemProficiencyLevel", scalar=Scalar.NORMALIZED_STRING, nillable=True)
    )
    exemplar_url: str | None = sif_field(
        spec=FieldSpec(wire="ExemplarURL", scalar=Scalar.TOKEN, nillable=True)
    )
    item_substituted_for_list: list[SubstituteItem] | None = sif_field(
        spec=FieldSpec(
            wire="ItemSubstitutedForList",
            model=SubstituteItem,
            item="SubstituteItem",
            nillable=True,
        )
    )
    content_description_list: list[str] | None = sif_field(
        spec=FieldSpec(
            wire="ContentDescriptionList",
            scalar=Scalar.NORMALIZED_STRING,
            item="ContentDescription",
            nillable=True,
        )
    )
    stimulus_list: list[Stimulus] | None = sif_field(
        spec=FieldSpec(wire="StimulusList", model=Stimulus, item="Stimulus", nillable=True)
    )
    nap_writing_rubric_list: list[NAPWritingRubric] | None = sif_field(
        spec=FieldSpec(
            wire="NAPWritingRubricList",
            model=NAPWritingRubric,
            item="NAPWritingRubric",
            nillable=True,
        )
    )


@dataclass(slots=True, kw_only=True, repr=False)
class CodeFrameTestItem(SifModel):
    """SIF ``CodeFrameTestItem``.

    Attributes:
        test_item_ref_id: The GUID of Test item object.
        sequence_number: Location of test item in testlet, as an ordinal.
        test_item_content: SIF ``TestItemContent``.
    """

    test_item_ref_id: str | None = sif_field(
        spec=FieldSpec(
            wire="TestItemRefId",
            scalar=Scalar.TOKEN,
            pattern="[a-fA-F0-9]{8}-[a-fA-F0-9]{4}-[a-fA-F0-9]{4}-[a-fA-F0-9]{4}-[a-fA-F0-9]{12}",
            required=True,
        )
    )
    sequence_number: int | None = sif_field(
        spec=FieldSpec(wire="SequenceNumber", scalar=Scalar.INTEGER, required=True)
    )
    test_item_content: NAPTestItemContent | None = sif_field(
        spec=FieldSpec(wire="TestItemContent", model=NAPTestItemContent, required=True)
    )


@dataclass(slots=True, kw_only=True, repr=False)
class NAPTestletCodeFrame(SifModel):
    """SIF ``NAPTestletCodeFrame``.

    Attributes:
        nap_testlet_ref_id: GUID of Testlet object.
        testlet_content: Contents of a Testlet in the context of NAP.
        test_item_list: List of test items.
    """

    nap_testlet_ref_id: str | None = sif_field(
        spec=FieldSpec(
            wire="NAPTestletRefId",
            scalar=Scalar.TOKEN,
            pattern="[a-fA-F0-9]{8}-[a-fA-F0-9]{4}-[a-fA-F0-9]{4}-[a-fA-F0-9]{4}-[a-fA-F0-9]{12}",
            nillable=True,
        )
    )
    testlet_content: NAPTestletContent | None = sif_field(
        spec=FieldSpec(wire="TestletContent", model=NAPTestletContent, required=True)
    )
    test_item_list: list[CodeFrameTestItem] | None = sif_field(
        spec=FieldSpec(wire="TestItemList", model=CodeFrameTestItem, item="TestItem", required=True)
    )


@dataclass(slots=True, kw_only=True, repr=False)
class TestDisruption(SifModel):
    """SIF ``TestDisruption``.

    This is an alert message that is associated with the student.

    Attributes:
        event: A description of a special event which disrupted the test session.
    """

    event: str | None = sif_field(
        spec=FieldSpec(wire="Event", scalar=Scalar.NORMALIZED_STRING, required=True)
    )


@dataclass(slots=True, kw_only=True, repr=False)
class AdjustmentContainer(SifModel):
    """SIF ``AdjustmentContainer``.

    Attributes:
        pnp_code_list: Personal Needs and Preferences Code(s) applied.
        booklet_type: Booklet Type to be used for the NAP test as an adjustment. Values:
            Braille.
    """

    pnp_code_list: list[codes.PNPCode | str] | None = sif_field(
        spec=FieldSpec(
            wire="PNPCodeList",
            scalar=Scalar.TOKEN,
            code=codes.PNPCode,
            item="PNPCode",
            required=True,
        )
    )
    booklet_type: str | None = sif_field(
        spec=FieldSpec(wire="BookletType", scalar=Scalar.TOKEN, nillable=True)
    )


@dataclass(slots=True, kw_only=True, repr=False)
class DomainScore(SifModel):
    """SIF ``DomainScore``.

    Attributes:
        raw_score: Raw Total score across all Marked Student Responses for the Domain.
        scaled_score_value: Weighted Likelihood Estimate for Domain, commonly known as scaled
            score.
        scaled_score_logit_value: Student ability for Domain in logits at 0.5 probability level.
        scaled_score_standard_error: Standard Error for Domain Scaled Score for this student.
        scaled_score_logit_standard_error: Standard Error for Domain Scaled Score for this
            student in logits.
        student_domain_band: The integer value of the performance band that the student's score
            is in for the NAP test domain.
        student_proficiency: The Skill Progression Level that the student's score is in for the
            NAP test domain.
        plausible_scaled_value_list: List of Plausible values used for reporting to determine
            cut off points, there are 5 per student per domain.
    """

    raw_score: Decimal | None = sif_field(
        spec=FieldSpec(wire="RawScore", scalar=Scalar.DECIMAL, required=True)
    )
    scaled_score_value: Decimal | None = sif_field(
        spec=FieldSpec(wire="ScaledScoreValue", scalar=Scalar.DECIMAL, required=True)
    )
    scaled_score_logit_value: Decimal | None = sif_field(
        spec=FieldSpec(wire="ScaledScoreLogitValue", scalar=Scalar.DECIMAL, required=True)
    )
    scaled_score_standard_error: Decimal | None = sif_field(
        spec=FieldSpec(wire="ScaledScoreStandardError", scalar=Scalar.DECIMAL, required=True)
    )
    scaled_score_logit_standard_error: Decimal | None = sif_field(
        spec=FieldSpec(wire="ScaledScoreLogitStandardError", scalar=Scalar.DECIMAL, required=True)
    )
    student_domain_band: int | None = sif_field(
        spec=FieldSpec(wire="StudentDomainBand", scalar=Scalar.INTEGER, required=True)
    )
    student_proficiency: str | None = sif_field(
        spec=FieldSpec(wire="StudentProficiency", scalar=Scalar.NORMALIZED_STRING, nillable=True)
    )
    plausible_scaled_value_list: list[Decimal] | None = sif_field(
        spec=FieldSpec(
            wire="PlausibleScaledValueList",
            scalar=Scalar.DECIMAL,
            item="PlausibleScaledValue",
            required=True,
        )
    )


@dataclass(slots=True, kw_only=True, repr=False)
class NAPTestletResponseItem(SifModel):
    """SIF ``NAPTestletResponseItem``.

    Scores received by the student for teach item in the testlet

    Attributes:
        nap_test_item_ref_id: The GUID that identifies this NAPLAN test item.
        nap_test_item_local_id: Local identifier for the test item.
        response: Student's response to the test item; can include the HTML formatted original
            response for writing.
        response_correctness: After the test has been scored, this value will indicate the
            correctness of the response. This element will be missing if the response has not
            yet been scored. For open ended items that are scored using a rubric, this value
            will also likely be missing. These items do not fall nicely into the right/wrong
            category. If the Student Response Set is empty (Sanctioned Abandonment or Refusal),
            set to NotAttempted.
        score: Score received by student for item.
        lapsed_time_item: Time taken for student to complete item.
        sequence_number: Location of test item in testlet, as an ordinal.
        item_weight: Weighting for item in calculation of raw scores for testlets, tests.
        subscore_list: Subscores contributing to the total mark.
    """

    nap_test_item_ref_id: str | None = sif_field(
        spec=FieldSpec(
            wire="NAPTestItemRefId",
            scalar=Scalar.TOKEN,
            pattern="[a-fA-F0-9]{8}-[a-fA-F0-9]{4}-[a-fA-F0-9]{4}-[a-fA-F0-9]{4}-[a-fA-F0-9]{12}",
            nillable=True,
        )
    )
    nap_test_item_local_id: str | None = sif_field(
        spec=FieldSpec(wire="NAPTestItemLocalId", scalar=Scalar.NORMALIZED_STRING, required=True)
    )
    response: str | None = sif_field(
        spec=FieldSpec(wire="Response", scalar=Scalar.STRING, nillable=True)
    )
    response_correctness: codes.NAPResponseCorrectness | str | None = sif_field(
        spec=FieldSpec(
            wire="ResponseCorrectness",
            scalar=Scalar.TOKEN,
            code=codes.NAPResponseCorrectness,
            required=True,
        )
    )
    score: Decimal | None = sif_field(
        spec=FieldSpec(wire="Score", scalar=Scalar.DECIMAL, nillable=True)
    )
    lapsed_time_item: str | None = sif_field(
        spec=FieldSpec(wire="LapsedTimeItem", scalar=Scalar.DURATION, nillable=True)
    )
    sequence_number: int | None = sif_field(
        spec=FieldSpec(wire="SequenceNumber", scalar=Scalar.INTEGER, required=True)
    )
    item_weight: Decimal | None = sif_field(
        spec=FieldSpec(wire="ItemWeight", scalar=Scalar.DECIMAL, required=True)
    )
    subscore_list: list[NAPSubscore] | None = sif_field(
        spec=FieldSpec(wire="SubscoreList", model=NAPSubscore, item="Subscore", nillable=True)
    )


@dataclass(slots=True, kw_only=True, repr=False)
class NAPTestletResponse(SifModel):
    """SIF ``NAPTestletResponse``.

    Attributes:
        nap_testlet_ref_id: The GUID for the testlet that the student is sitting. May be linking
            to prior codeframe download.
        nap_testlet_local_id: Local identifier of NAP testlet.
        testlet_sub_score: Weighted Total score across all Marked Student Responses for the
            testlet.
        item_response_list: List of item responses.
    """

    nap_testlet_ref_id: str | None = sif_field(
        spec=FieldSpec(
            wire="NAPTestletRefId",
            scalar=Scalar.TOKEN,
            pattern="[a-fA-F0-9]{8}-[a-fA-F0-9]{4}-[a-fA-F0-9]{4}-[a-fA-F0-9]{4}-[a-fA-F0-9]{12}",
            nillable=True,
        )
    )
    nap_testlet_local_id: str | None = sif_field(
        spec=FieldSpec(wire="NAPTestletLocalId", scalar=Scalar.NORMALIZED_STRING, required=True)
    )
    testlet_sub_score: Decimal | None = sif_field(
        spec=FieldSpec(wire="TestletSubScore", scalar=Scalar.DECIMAL, nillable=True)
    )
    item_response_list: list[NAPTestletResponseItem] | None = sif_field(
        spec=FieldSpec(
            wire="ItemResponseList",
            model=NAPTestletResponseItem,
            item="ItemResponse",
            required=True,
        )
    )


@dataclass(slots=True, kw_only=True, repr=False)
class NAPTestItem2(SifModel):
    """SIF ``NAPTestItem2``.

    Attributes:
        test_item_ref_id: The GUID that identifies the test item.
        test_item_local_id: Local identifier of the test item.
        sequence_number: Location of test item in testlet, as an ordinal.
    """

    test_item_ref_id: str | None = sif_field(
        spec=FieldSpec(
            wire="TestItemRefId",
            scalar=Scalar.TOKEN,
            pattern="[a-fA-F0-9]{8}-[a-fA-F0-9]{4}-[a-fA-F0-9]{4}-[a-fA-F0-9]{4}-[a-fA-F0-9]{12}",
            required=True,
        )
    )
    test_item_local_id: str | None = sif_field(
        spec=FieldSpec(wire="TestItemLocalId", scalar=Scalar.NORMALIZED_STRING, required=True)
    )
    sequence_number: int | None = sif_field(
        spec=FieldSpec(wire="SequenceNumber", scalar=Scalar.INTEGER, required=True)
    )


@dataclass(slots=True, kw_only=True, repr=False)
class LibraryItemInfo(SifModel):
    """SIF ``LibraryItemInfo``.

    This element contains the information about the library item. Most Transaction elements will
    contain this element. However, certain types of fines assessed to the student like "talking
    in class", "running in library", etc. do not have a corresponding item so that Transaction
    instance would not contain an ItemInfo.

    Attributes:
        type: Type of item being referenced.
        title: The title of the item being referenced by this Transaction.
        author: The author of the item being referenced by this Transaction.
        electronic_id: Electronic identifier associated with this Transaction.
        call_number: The library call number, if any, assigned to this item.
        isbn: ISBN (International Standard Book Number) is a unique identifier for this book.
        cost: The cost of this item.
        replacement_cost: The replacement cost of this item.
    """

    type: str | None = sif_field(
        spec=FieldSpec(wire="Type", scalar=Scalar.TOKEN, kind=Kind.ATTRIBUTE, required=True)
    )
    title: str | None = sif_field(spec=FieldSpec(wire="Title", scalar=Scalar.STRING, required=True))
    author: str | None = sif_field(
        spec=FieldSpec(wire="Author", scalar=Scalar.STRING, nillable=True)
    )
    electronic_id: ElectronicId | None = sif_field(
        spec=FieldSpec(wire="ElectronicId", model=ElectronicId, nillable=True)
    )
    call_number: str | None = sif_field(
        spec=FieldSpec(wire="CallNumber", scalar=Scalar.STRING, nillable=True)
    )
    isbn: str | None = sif_field(spec=FieldSpec(wire="ISBN", scalar=Scalar.STRING, nillable=True))
    cost: MonetaryAmount | None = sif_field(
        spec=FieldSpec(wire="Cost", model=MonetaryAmount, nillable=True)
    )
    replacement_cost: MonetaryAmount | None = sif_field(
        spec=FieldSpec(wire="ReplacementCost", model=MonetaryAmount, nillable=True)
    )


@dataclass(slots=True, kw_only=True, repr=False)
class CheckoutInfo(SifModel):
    """SIF ``CheckoutInfo``.

    If the item is currently checked out to this person, this element contains the date and time
    that the item is due to be returned.

    Attributes:
        checked_out_on: The date and time that this item is was checked out.
        return_by: The date and time that this item is due to be returned.
        renewal_count: The number of times this item has been renewed by this patron. On initial
            checkout, this value will be 0.
    """

    checked_out_on: dt.datetime | None = sif_field(
        spec=FieldSpec(wire="CheckedOutOn", scalar=Scalar.DATE_TIME, required=True)
    )
    return_by: dt.datetime | None = sif_field(
        spec=FieldSpec(wire="ReturnBy", scalar=Scalar.DATE_TIME, required=True)
    )
    renewal_count: int | None = sif_field(
        spec=FieldSpec(wire="RenewalCount", scalar=Scalar.UNSIGNED_INT, nillable=True)
    )


@dataclass(slots=True, kw_only=True, repr=False)
class FineInfo(SifModel):
    """SIF ``FineInfo``.

    If the item has a fine assessed to this person, this element will contain the information
    about the fine.

    Attributes:
        type: Type of fine assessed to this patron and item. A corresponding ItemInfo is
            required for all FineInfo types except "Other" and "Refund" where it is permissible
            to omit the ItemInfo element if there isn't an item associated with the fine.
        assessed: The date and time that this fine was assessed to the patron.
        description: More detailed information concerning the assessed fine or refund.
        amount: The current balance of the fine expressed as a positive number.
        reference: An application-specific reference identifier for the fine being assessed,
            paid, or refunded. It is intended to identify a specific fine transaction allowing
            consumers to include this information in Billing or Payment events sent to the
            library application.
    """

    type: str | None = sif_field(
        spec=FieldSpec(wire="Type", scalar=Scalar.TOKEN, kind=Kind.ATTRIBUTE, required=True)
    )
    assessed: dt.datetime | None = sif_field(
        spec=FieldSpec(wire="Assessed", scalar=Scalar.DATE_TIME, required=True)
    )
    description: str | None = sif_field(
        spec=FieldSpec(wire="Description", scalar=Scalar.STRING, nillable=True)
    )
    amount: MonetaryAmount | None = sif_field(
        spec=FieldSpec(wire="Amount", model=MonetaryAmount, required=True)
    )
    reference: str | None = sif_field(
        spec=FieldSpec(wire="Reference", scalar=Scalar.STRING, nillable=True)
    )


@dataclass(slots=True, kw_only=True, repr=False)
class HoldInfo(SifModel):
    """SIF ``HoldInfo``.

    If the item has a hold placed on it by a patron, this element will contain the information
    about the hold.

    Attributes:
        type: The type of hold being referenced.
        date_placed: The date that the patron placed the hold.
        date_needed: The date that the patron needs this item by.
        reservation_expiry: The date when this reservation will expire freeing the item to be
            assigned to another patron.
        made_available: The date that this item became available for the patron to pick up.
        expires: The date when this ready hold will expire freeing the item to be assigned to
            another patron.
    """

    type: str | None = sif_field(
        spec=FieldSpec(wire="Type", scalar=Scalar.TOKEN, kind=Kind.ATTRIBUTE, required=True)
    )
    date_placed: dt.date | None = sif_field(
        spec=FieldSpec(wire="DatePlaced", scalar=Scalar.DATE, required=True)
    )
    date_needed: dt.date | None = sif_field(
        spec=FieldSpec(wire="DateNeeded", scalar=Scalar.DATE, nillable=True)
    )
    reservation_expiry: dt.date | None = sif_field(
        spec=FieldSpec(wire="ReservationExpiry", scalar=Scalar.DATE, nillable=True)
    )
    made_available: dt.date | None = sif_field(
        spec=FieldSpec(wire="MadeAvailable", scalar=Scalar.DATE, nillable=True)
    )
    expires: dt.date | None = sif_field(
        spec=FieldSpec(wire="Expires", scalar=Scalar.DATE, nillable=True)
    )


@dataclass(slots=True, kw_only=True, repr=False)
class LibraryTransaction(SifModel):
    """SIF ``LibraryTransaction``.

    Contains information about library transactions for the referenced patron. These include
    items that are checked out or have fines or holds placed on them.

    Attributes:
        item_info: If this transaction has an item associated with it, this element contains the
            information about the item. Most Transaction elements will contain this element.
            However, certain types of fines assessed to the student like "talking in class",
            "running in library", etc. do not have a corresponding item so that Transaction
            instance would not contain an ItemInfo.
        checkout_info: If the item is currently checked out to this person, this element
            contains the date and time that the item is due to be returned.
        fine_info_list: List of fines assessed.
        hold_info_list: List of holds placed.
    """

    item_info: LibraryItemInfo | None = sif_field(
        spec=FieldSpec(wire="ItemInfo", model=LibraryItemInfo, nillable=True)
    )
    checkout_info: CheckoutInfo | None = sif_field(
        spec=FieldSpec(wire="CheckoutInfo", model=CheckoutInfo, nillable=True)
    )
    fine_info_list: list[FineInfo] | None = sif_field(
        spec=FieldSpec(wire="FineInfoList", model=FineInfo, item="FineInfo", nillable=True)
    )
    hold_info_list: list[HoldInfo] | None = sif_field(
        spec=FieldSpec(wire="HoldInfoList", model=HoldInfo, item="HoldInfo", nillable=True)
    )


@dataclass(slots=True, kw_only=True, repr=False)
class LibraryMessage(SifModel):
    """SIF ``LibraryMessage``.

    Attributes:
        priority: The level of urgency associated with this message.
        priority_codeset: A unique indicator (usually a URL) that points to the codeset used.
        sent: The date and time that this message was originally sent.
        text: The contents of the message.
    """

    priority: str | None = sif_field(
        spec=FieldSpec(wire="Priority", scalar=Scalar.TOKEN, kind=Kind.ATTRIBUTE, required=True)
    )
    priority_codeset: str | None = sif_field(
        spec=FieldSpec(wire="PriorityCodeset", scalar=Scalar.TOKEN, kind=Kind.ATTRIBUTE)
    )
    sent: dt.datetime | None = sif_field(
        spec=FieldSpec(wire="Sent", scalar=Scalar.DATE_TIME, nillable=True)
    )
    text: str | None = sif_field(spec=FieldSpec(wire="Text", scalar=Scalar.STRING, required=True))


@dataclass(slots=True, kw_only=True, repr=False)
class ScheduledActivityOverride(SifModel):
    """SIF ``ScheduledActivityOverride``.

    This flag should be used to indicate whether or not this ScheduledActivity overrides a
    previous ScheduledActivity. In any initial provisioning this element should NOT be provided.

    Attributes:
        date_of_override: The date needs to be provided if Override=Yes.
        value: The text of the element.
    """

    date_of_override: dt.date | None = sif_field(
        spec=FieldSpec(wire="DateOfOverride", scalar=Scalar.DATE, kind=Kind.ATTRIBUTE)
    )
    value: codes.YesOrNoCategory | str | None = sif_field(
        spec=FieldSpec(
            wire="", scalar=Scalar.TOKEN, code=codes.YesOrNoCategory, kind=Kind.TEXT, required=True
        )
    )


@dataclass(slots=True, kw_only=True, repr=False)
class TimeTableChangeReason(SifModel):
    """SIF ``TimeTableChangeReason``.

    One of the applicable rationales behind the updates provided in a ScheduledActivity object,
    if it is being used to update a previous ScheduledActivity or TimeTableCell. Each such
    rationale is described with a single codeset value.

    Attributes:
        time_table_change_type: The type of rationale behind the update.
        time_table_change_notes: Free text description of the specific update, with additional
            information. This can include a school-assigned code for the update rationale.
    """

    time_table_change_type: codes.TimeTableChangeType | str | None = sif_field(
        spec=FieldSpec(
            wire="TimeTableChangeType",
            scalar=Scalar.TOKEN,
            code=codes.TimeTableChangeType,
            required=True,
        )
    )
    time_table_change_notes: str | None = sif_field(
        spec=FieldSpec(wire="TimeTableChangeNotes", scalar=Scalar.NORMALIZED_STRING, nillable=True)
    )


@dataclass(slots=True, kw_only=True, repr=False)
class MediumOfInstruction(SifModel):
    """SIF ``MediumOfInstruction``.

    Medium through which the student receives instructional communication from the teacher.

    Attributes:
        code: Code representing the medium of instruction.
        other_code_list: SIF ``OtherCodeList``.
    """

    code: codes.MediumOfInstruction | str | None = sif_field(
        spec=FieldSpec(
            wire="Code", scalar=Scalar.TOKEN, code=codes.MediumOfInstruction, required=True
        )
    )
    other_code_list: list[OtherCode] | None = sif_field(
        spec=FieldSpec(
            wire="OtherCodeList",
            model=OtherCode,
            item="OtherCode",
            items_required=True,
            nillable=True,
        )
    )


@dataclass(slots=True, kw_only=True, repr=False)
class LanguageOfInstruction(SifModel):
    """SIF ``LanguageOfInstruction``.

    Language in which the section is taught.

    Attributes:
        code: Code representing the language of instruction.
        other_code_list: SIF ``OtherCodeList``.
    """

    code: codes.AustralianStandardClassificationOfLanguagesASCL | str | None = sif_field(
        spec=FieldSpec(
            wire="Code",
            scalar=Scalar.TOKEN,
            code=codes.AustralianStandardClassificationOfLanguagesASCL,
            required=True,
        )
    )
    other_code_list: list[OtherCode] | None = sif_field(
        spec=FieldSpec(
            wire="OtherCodeList",
            model=OtherCode,
            item="OtherCode",
            items_required=True,
            nillable=True,
        )
    )


@dataclass(slots=True, kw_only=True, repr=False)
class LocationOfInstruction(SifModel):
    """SIF ``LocationOfInstruction``.

    Description of the location in which the section is taught.

    Attributes:
        code: Code representing the location of instruction.
        other_code_list: SIF ``OtherCodeList``.
    """

    code: codes.ReceivingLocationOfInstruction | str | None = sif_field(
        spec=FieldSpec(
            wire="Code",
            scalar=Scalar.TOKEN,
            code=codes.ReceivingLocationOfInstruction,
            required=True,
        )
    )
    other_code_list: list[OtherCode] | None = sif_field(
        spec=FieldSpec(
            wire="OtherCodeList",
            model=OtherCode,
            item="OtherCode",
            items_required=True,
            nillable=True,
        )
    )


@dataclass(slots=True, kw_only=True, repr=False)
class SchoolCourseInfoOverride(SifModel):
    """SIF ``SchoolCourseInfoOverride``.

    Optional overrides of the course information for this section.

    Attributes:
        override: Designates whether or not SchoolCourseInfo information has been overridden
            with different values for this section.
        course_code: Override of the school-defined course code for this section.
        state_course_code: Override of the state-defined course code for this section.
        district_course_code: Override of the district course code for this section.
        subject_area: Override of the subject matter area for this section.
        course_title: Override of the course title for this section.
        instructional_level: Override of the instructional level for this section.
        course_credits: Override of the course credits for this section.
    """

    override: codes.SchoolCourseInfoOverrideOverride | str | None = sif_field(
        spec=FieldSpec(
            wire="Override",
            scalar=Scalar.TOKEN,
            code=codes.SchoolCourseInfoOverrideOverride,
            kind=Kind.ATTRIBUTE,
            required=True,
        )
    )
    course_code: str | None = sif_field(
        spec=FieldSpec(wire="CourseCode", scalar=Scalar.NORMALIZED_STRING, nillable=True)
    )
    state_course_code: str | None = sif_field(
        spec=FieldSpec(wire="StateCourseCode", scalar=Scalar.NORMALIZED_STRING, nillable=True)
    )
    district_course_code: str | None = sif_field(
        spec=FieldSpec(wire="DistrictCourseCode", scalar=Scalar.NORMALIZED_STRING, nillable=True)
    )
    subject_area: SubjectArea | None = sif_field(
        spec=FieldSpec(wire="SubjectArea", model=SubjectArea, nillable=True)
    )
    course_title: str | None = sif_field(
        spec=FieldSpec(wire="CourseTitle", scalar=Scalar.NORMALIZED_STRING, nillable=True)
    )
    instructional_level: str | None = sif_field(
        spec=FieldSpec(wire="InstructionalLevel", scalar=Scalar.NORMALIZED_STRING, nillable=True)
    )
    course_credits: str | None = sif_field(
        spec=FieldSpec(wire="CourseCredits", scalar=Scalar.NORMALIZED_STRING, nillable=True)
    )


@dataclass(slots=True, kw_only=True, repr=False)
class TeachingGroupStudent(SifModel):
    """SIF ``TeachingGroupStudent``.

    Students who belong to the TeachingGroup

    Attributes:
        student_personal_ref_id: GUID from the StudentPersonal that identifies the student.
            Either StudentPersonalRefidId or StudentLocalId should be supplied.
        student_local_id: Local Id of the Student. Either StudentPersonalRefidId or
            StudentLocalId should be supplied.
        name: Name of student
    """

    student_personal_ref_id: str | None = sif_field(
        spec=FieldSpec(
            wire="StudentPersonalRefId",
            scalar=Scalar.TOKEN,
            pattern="[a-fA-F0-9]{8}-[a-fA-F0-9]{4}-[a-fA-F0-9]{4}-[a-fA-F0-9]{4}-[a-fA-F0-9]{12}",
            nillable=True,
        )
    )
    student_local_id: str | None = sif_field(
        spec=FieldSpec(wire="StudentLocalId", scalar=Scalar.NORMALIZED_STRING, nillable=True)
    )
    name: NameOfRecord | None = sif_field(
        spec=FieldSpec(wire="Name", model=NameOfRecord, nillable=True)
    )


@dataclass(slots=True, kw_only=True, repr=False)
class TeachingGroupTeacher(SifModel):
    """SIF ``TeachingGroupTeacher``.

    Teacher associated with the Teaching group - may or may not be the teacher timetabled in the
    schedule

    Attributes:
        staff_personal_ref_id: GUID from the StaffPersonal Object that identifies the Staff
            member. Either StaffPersonalRefidId or StaffLocalId should be supplied.
        staff_local_id: LocalId of the Staff member. Either StaffPersonalRefidId or StaffLocalId
            should be supplied.
        name: Name of Staff Member.
        association: Association with the Teaching Group (free format for this release)
    """

    staff_personal_ref_id: str | None = sif_field(
        spec=FieldSpec(
            wire="StaffPersonalRefId",
            scalar=Scalar.TOKEN,
            pattern="[a-fA-F0-9]{8}-[a-fA-F0-9]{4}-[a-fA-F0-9]{4}-[a-fA-F0-9]{4}-[a-fA-F0-9]{12}",
            nillable=True,
        )
    )
    staff_local_id: str | None = sif_field(
        spec=FieldSpec(wire="StaffLocalId", scalar=Scalar.NORMALIZED_STRING, nillable=True)
    )
    name: NameOfRecord | None = sif_field(
        spec=FieldSpec(wire="Name", model=NameOfRecord, nillable=True)
    )
    association: str | None = sif_field(
        spec=FieldSpec(wire="Association", scalar=Scalar.NORMALIZED_STRING, required=True)
    )


@dataclass(slots=True, kw_only=True, repr=False)
class TeachingGroupPeriod(SifModel):
    """SIF ``TeachingGroupPeriod``.

    Timeslot information that can be published by an SIS which is a subset of information
    available in the TimeTableCell object.

    Attributes:
        time_table_cell_ref_id: If the TimeTableCell has been previously published, this
            reference can be provided as a connection to more detailed schedule information.
        room_number: Room number as presented to the user/application.
        staff_local_id: Local Id of Staff member scheduled to take this class.
        day_id: Day Id
        period_id: Period Id within the Day Id. Either Period Id or starting time must be
            provided.
        start_time: Starting time of class within the Day Id. Either Period Id or starting time
            must be provided.
        cell_type: Type of Lesson/Session eg Teaching, Lunch etc
    """

    time_table_cell_ref_id: str | None = sif_field(
        spec=FieldSpec(
            wire="TimeTableCellRefId",
            scalar=Scalar.TOKEN,
            pattern="[a-fA-F0-9]{8}-[a-fA-F0-9]{4}-[a-fA-F0-9]{4}-[a-fA-F0-9]{4}-[a-fA-F0-9]{12}",
            nillable=True,
        )
    )
    room_number: str | None = sif_field(
        spec=FieldSpec(wire="RoomNumber", scalar=Scalar.NORMALIZED_STRING, nillable=True)
    )
    staff_local_id: str | None = sif_field(
        spec=FieldSpec(wire="StaffLocalId", scalar=Scalar.NORMALIZED_STRING, nillable=True)
    )
    day_id: str | None = sif_field(
        spec=FieldSpec(wire="DayId", scalar=Scalar.NORMALIZED_STRING, required=True)
    )
    period_id: str | None = sif_field(
        spec=FieldSpec(wire="PeriodId", scalar=Scalar.NORMALIZED_STRING, nillable=True)
    )
    start_time: dt.time | None = sif_field(
        spec=FieldSpec(wire="StartTime", scalar=Scalar.TIME, nillable=True)
    )
    cell_type: str | None = sif_field(
        spec=FieldSpec(wire="CellType", scalar=Scalar.NORMALIZED_STRING, nillable=True)
    )


@dataclass(slots=True, kw_only=True, repr=False)
class TimeTablePeriod(SifModel):
    """SIF ``TimeTablePeriod``.

    Container for TimeTablePeriods in a Time Table Day

    Attributes:
        period_id: Period in Day Identifier
        period_title: Title of Period eg. Session 1 or Period 1
        bell_period: Indicates if this Period will require a 'bell', if 'yes' the following
            elements can be provided in the TimeTable Object.
        start_time: The starting time for the bell period.
        end_time: The ending time for the bell period.
        regular_school_period: Indicates if the bell period is part of the regular school day
            (i.e. is not a before or after school or break period).
        instructional_minutes: The number of minutes to be counted for instruction for the bell
            period.
        use_in_attendance_calculations: Indicates if the bell period should be included in
            attendance calculations.
    """

    period_id: str | None = sif_field(
        spec=FieldSpec(wire="PeriodId", scalar=Scalar.NORMALIZED_STRING, required=True)
    )
    period_title: str | None = sif_field(
        spec=FieldSpec(wire="PeriodTitle", scalar=Scalar.NORMALIZED_STRING, required=True)
    )
    bell_period: codes.TimeTablePeriodBellPeriod | str | None = sif_field(
        spec=FieldSpec(
            wire="BellPeriod",
            scalar=Scalar.TOKEN,
            code=codes.TimeTablePeriodBellPeriod,
            nillable=True,
        )
    )
    start_time: dt.time | None = sif_field(
        spec=FieldSpec(wire="StartTime", scalar=Scalar.TIME, nillable=True)
    )
    end_time: dt.time | None = sif_field(
        spec=FieldSpec(wire="EndTime", scalar=Scalar.TIME, nillable=True)
    )
    regular_school_period: codes.TimeTablePeriodRegularSchoolPeriod | str | None = sif_field(
        spec=FieldSpec(
            wire="RegularSchoolPeriod",
            scalar=Scalar.TOKEN,
            code=codes.TimeTablePeriodRegularSchoolPeriod,
            nillable=True,
        )
    )
    instructional_minutes: int | None = sif_field(
        spec=FieldSpec(wire="InstructionalMinutes", scalar=Scalar.UNSIGNED_INT, nillable=True)
    )
    use_in_attendance_calculations: (
        codes.TimeTablePeriodUseInAttendanceCalculations | str | None
    ) = sif_field(
        spec=FieldSpec(
            wire="UseInAttendanceCalculations",
            scalar=Scalar.TOKEN,
            code=codes.TimeTablePeriodUseInAttendanceCalculations,
            nillable=True,
        )
    )


@dataclass(slots=True, kw_only=True, repr=False)
class TimeTableDay(SifModel):
    """SIF ``TimeTableDay``.

    This element identifies a 'day' in a TimeTable.

    Attributes:
        day_id: Local Time Table Identifier
        day_title: Title of the day referred to.
        time_table_period_list: List of Timetable periods.
    """

    day_id: str | None = sif_field(
        spec=FieldSpec(wire="DayId", scalar=Scalar.NORMALIZED_STRING, required=True)
    )
    day_title: str | None = sif_field(
        spec=FieldSpec(wire="DayTitle", scalar=Scalar.NORMALIZED_STRING, required=True)
    )
    time_table_period_list: list[TimeTablePeriod] | None = sif_field(
        spec=FieldSpec(
            wire="TimeTablePeriodList",
            model=TimeTablePeriod,
            item="TimeTablePeriod",
            items_required=True,
            required=True,
        )
    )


@dataclass(slots=True, kw_only=True, repr=False)
class TimeTableSchedule(SifModel):
    """SIF ``TimeTableSchedule``.

    .

    Attributes:
        school_info_ref_id: Optional, the GUID of the SchoolInfo Object if this object is known
            in the zone.
        school_year: School year for which the information is applicable, expressed as the
            four-digit year in which the school year ends (e.g., "2007").
        local_id: Local TimeTable ID
        title: Unique Name of the proposed Time Table
        days_per_cycle: Max Number of days per Time Table cycle
        periods_per_day: Max Number of periods per Time Table Day
        teaching_periods_per_day: Teaching periods per day if different to PeriodsPerDay
        school_local_id: Optional Local School Id
        school_name: The school name in plain text.
        time_table_creation_date: Date Schedule was created or last edited.
        start_date: First day of TimeTable.
        end_date: Last day of the TimeTable.
        time_table_day_list: Container for TimeTableDays in Schedule
    """

    school_info_ref_id: str | None = sif_field(
        spec=FieldSpec(
            wire="SchoolInfoRefId",
            scalar=Scalar.TOKEN,
            pattern="[a-fA-F0-9]{8}-[a-fA-F0-9]{4}-[a-fA-F0-9]{4}-[a-fA-F0-9]{4}-[a-fA-F0-9]{12}",
            nillable=True,
            privacy=Privacy.LOW,
        )
    )
    school_year: int | None = sif_field(
        spec=FieldSpec(wire="SchoolYear", scalar=Scalar.G_YEAR, required=True, privacy=Privacy.LOW)
    )
    local_id: str | None = sif_field(
        spec=FieldSpec(
            wire="LocalId", scalar=Scalar.NORMALIZED_STRING, nillable=True, privacy=Privacy.LOW
        )
    )
    title: str | None = sif_field(
        spec=FieldSpec(
            wire="Title", scalar=Scalar.NORMALIZED_STRING, required=True, privacy=Privacy.LOW
        )
    )
    days_per_cycle: int | None = sif_field(
        spec=FieldSpec(
            wire="DaysPerCycle", scalar=Scalar.UNSIGNED_INT, required=True, privacy=Privacy.LOW
        )
    )
    periods_per_day: int | None = sif_field(
        spec=FieldSpec(
            wire="PeriodsPerDay", scalar=Scalar.UNSIGNED_INT, required=True, privacy=Privacy.LOW
        )
    )
    teaching_periods_per_day: int | None = sif_field(
        spec=FieldSpec(
            wire="TeachingPeriodsPerDay",
            scalar=Scalar.UNSIGNED_INT,
            nillable=True,
            privacy=Privacy.LOW,
        )
    )
    school_local_id: str | None = sif_field(
        spec=FieldSpec(
            wire="SchoolLocalId",
            scalar=Scalar.NORMALIZED_STRING,
            nillable=True,
            privacy=Privacy.LOW,
        )
    )
    school_name: str | None = sif_field(
        spec=FieldSpec(
            wire="SchoolName", scalar=Scalar.NORMALIZED_STRING, nillable=True, privacy=Privacy.LOW
        )
    )
    time_table_creation_date: dt.date | None = sif_field(
        spec=FieldSpec(
            wire="TimeTableCreationDate", scalar=Scalar.DATE, nillable=True, privacy=Privacy.LOW
        )
    )
    start_date: dt.date | None = sif_field(
        spec=FieldSpec(wire="StartDate", scalar=Scalar.DATE, nillable=True, privacy=Privacy.LOW)
    )
    end_date: dt.date | None = sif_field(
        spec=FieldSpec(wire="EndDate", scalar=Scalar.DATE, nillable=True, privacy=Privacy.LOW)
    )
    time_table_day_list: list[TimeTableDay] | None = sif_field(
        spec=FieldSpec(
            wire="TimeTableDayList",
            model=TimeTableDay,
            item="TimeTableDay",
            items_required=True,
            required=True,
            privacy=Privacy.LOW,
        )
    )


@dataclass(slots=True, kw_only=True, repr=False)
class TimeTableScheduleCell(SifModel):
    """SIF ``TimeTableScheduleCell``.

    .

    Attributes:
        time_table_schedule_cell_local_id: Local Identifier of this cell. Must be provided by
            the publisher.
        time_table_subject_ref_id: The GUID of the Subject that this Cell is scheduling
        teaching_group_guid: The GUID of the TeachingGroup being scheduled, provivded by the
            editor, the Provider of the endpoint can use this as a RefId, if they wish to.
        room_info_ref_id: The GUID of the Resource being Scheduled
        staff_personal_ref_id: The GUID of the Staff Member being Scheduled
        time_table_local_id: Time Table Local Identifier
        subject_local_id: Subject Local Id
        teaching_group_local_id: Teaching Group
        room_number: Room number as presented to the user/application.
        staff_local_id: Staff LocalId
        day_id: Day Id
        period_id: Period Id within the Day Id
        cell_type: Type of Lesson/Session eg Teaching, Lunch etc
        school_info_ref_id: Optional, the GUID of the SchoolInfo Object if this object is known
            in the zone
        school_local_id: Optional, Local School Id
        teacher_list: A listing of the teachers assigned to the activity, and the type of
            supervision they are credited with. If no teachers are listed, the activity is
            assumed to be unsupervised.
        room_list: List of rooms in which the scheduled activity is held. Used for onsite venues
            which are represented in the source system as rooms. Can include large venues
            (ovals, library, etc), if they have been represented as rooms; source system
            practice varies.
    """

    time_table_schedule_cell_local_id: str | None = sif_field(
        spec=FieldSpec(
            wire="TimeTableScheduleCellLocalId",
            scalar=Scalar.NORMALIZED_STRING,
            required=True,
            privacy=Privacy.LOW,
        )
    )
    time_table_subject_ref_id: str | None = sif_field(
        spec=FieldSpec(
            wire="TimeTableSubjectRefId",
            scalar=Scalar.TOKEN,
            pattern="[a-fA-F0-9]{8}-[a-fA-F0-9]{4}-[a-fA-F0-9]{4}-[a-fA-F0-9]{4}-[a-fA-F0-9]{12}",
            nillable=True,
            privacy=Privacy.LOW,
        )
    )
    teaching_group_guid: str | None = sif_field(
        spec=FieldSpec(
            wire="TeachingGroupGUID",
            scalar=Scalar.TOKEN,
            pattern="[a-fA-F0-9]{8}-[a-fA-F0-9]{4}-[a-fA-F0-9]{4}-[a-fA-F0-9]{4}-[a-fA-F0-9]{12}",
            required=True,
            privacy=Privacy.LOW,
        )
    )
    room_info_ref_id: str | None = sif_field(
        spec=FieldSpec(
            wire="RoomInfoRefId",
            scalar=Scalar.TOKEN,
            pattern="[a-fA-F0-9]{8}-[a-fA-F0-9]{4}-[a-fA-F0-9]{4}-[a-fA-F0-9]{4}-[a-fA-F0-9]{12}",
            nillable=True,
            privacy=Privacy.LOW,
        )
    )
    staff_personal_ref_id: str | None = sif_field(
        spec=FieldSpec(
            wire="StaffPersonalRefId",
            scalar=Scalar.TOKEN,
            pattern="[a-fA-F0-9]{8}-[a-fA-F0-9]{4}-[a-fA-F0-9]{4}-[a-fA-F0-9]{4}-[a-fA-F0-9]{12}",
            nillable=True,
            privacy=Privacy.LOW,
        )
    )
    time_table_local_id: str | None = sif_field(
        spec=FieldSpec(
            wire="TimeTableLocalId",
            scalar=Scalar.NORMALIZED_STRING,
            nillable=True,
            privacy=Privacy.LOW,
        )
    )
    subject_local_id: str | None = sif_field(
        spec=FieldSpec(
            wire="SubjectLocalId",
            scalar=Scalar.NORMALIZED_STRING,
            nillable=True,
            privacy=Privacy.LOW,
        )
    )
    teaching_group_local_id: str | None = sif_field(
        spec=FieldSpec(
            wire="TeachingGroupLocalId",
            scalar=Scalar.NORMALIZED_STRING,
            nillable=True,
            privacy=Privacy.LOW,
        )
    )
    room_number: str | None = sif_field(
        spec=FieldSpec(
            wire="RoomNumber", scalar=Scalar.NORMALIZED_STRING, nillable=True, privacy=Privacy.LOW
        )
    )
    staff_local_id: str | None = sif_field(
        spec=FieldSpec(
            wire="StaffLocalId", scalar=Scalar.NORMALIZED_STRING, nillable=True, privacy=Privacy.LOW
        )
    )
    day_id: str | None = sif_field(
        spec=FieldSpec(
            wire="DayId", scalar=Scalar.NORMALIZED_STRING, required=True, privacy=Privacy.LOW
        )
    )
    period_id: str | None = sif_field(
        spec=FieldSpec(
            wire="PeriodId", scalar=Scalar.NORMALIZED_STRING, required=True, privacy=Privacy.LOW
        )
    )
    cell_type: str | None = sif_field(
        spec=FieldSpec(
            wire="CellType", scalar=Scalar.NORMALIZED_STRING, required=True, privacy=Privacy.LOW
        )
    )
    school_info_ref_id: str | None = sif_field(
        spec=FieldSpec(
            wire="SchoolInfoRefId",
            scalar=Scalar.TOKEN,
            pattern="[a-fA-F0-9]{8}-[a-fA-F0-9]{4}-[a-fA-F0-9]{4}-[a-fA-F0-9]{4}-[a-fA-F0-9]{12}",
            nillable=True,
            privacy=Privacy.LOW,
        )
    )
    school_local_id: str | None = sif_field(
        spec=FieldSpec(
            wire="SchoolLocalId",
            scalar=Scalar.NORMALIZED_STRING,
            nillable=True,
            privacy=Privacy.LOW,
        )
    )
    teacher_list: list[TeacherCover] | None = sif_field(
        spec=FieldSpec(
            wire="TeacherList",
            model=TeacherCover,
            item="TeacherCover",
            items_required=True,
            nillable=True,
            privacy=Privacy.LOW,
        )
    )
    room_list: list[str] | None = sif_field(
        spec=FieldSpec(
            wire="RoomList",
            scalar=Scalar.TOKEN,
            pattern="[a-fA-F0-9]{8}-[a-fA-F0-9]{4}-[a-fA-F0-9]{4}-[a-fA-F0-9]{4}-[a-fA-F0-9]{12}",
            item="RoomInfoRefId",
            items_required=True,
            nillable=True,
            privacy=Privacy.LOW,
        )
    )


@dataclass(slots=True, kw_only=True, repr=False)
class TeachingGroupSchedule(SifModel):
    """SIF ``TeachingGroupSchedule``.

    .

    Attributes:
        editor_guid: The GUID of the TeachingGroup as provided by the 'editor' or TT vendor.
            Final provider of the end point may use this as the official RefId of the
            publishable TeachingGroup Object.
        school_year: School year for which the information is applicable, expressed as the
            four-digit year in which the school year ends (e.g., "2007").
        local_id: LocalId of the Teaching Group (previously ClassIndicator).
        short_name: Short free format label that describes the group.
        long_name: Longer description if required.
        group_type: Added to allow local implementations to filter on categories of Teaching
            Group. Where there is a need to filter particular groups based on their types for
            particular functions; group type provides the means of identifying the type of group
            such as roll class or subject class for instance and treat them accordingly.
        set: Set Number (UK)
        block: Block (UK)
        curriculum_level: Assessment Stage eg VELS Level
        school_info_ref_id: GUID of SchoolInfo object this teaching group belongs to.
        school_local_id: Local School Id.
        school_course_info_ref_id: GUID of SchoolCourseInfo object this teaching group is part
            of.
        school_course_local_id: Local Course Id.
        time_table_subject_ref_id: GUID of TimeTableSubject object this teaching group belongs
            to.
        time_table_subject_local_id: Local subject Id.
        semester: Semester, Term, or Quarter subject offered.
        student_list: List of Students in this Teaching Group
        teacher_list: A List of teachers associated with the group - may or may not include the
            teacher timetabled in the schedule.
        min_class_size: Minimum class size.
        max_class_size: Maximum class size
        teaching_group_period_list: A List of schedule information that can be published by an
            SIS which is a subset of information available in the TimeTableCell object.
    """

    editor_guid: str | None = sif_field(
        spec=FieldSpec(
            wire="EditorGUID",
            scalar=Scalar.TOKEN,
            pattern="[a-fA-F0-9]{8}-[a-fA-F0-9]{4}-[a-fA-F0-9]{4}-[a-fA-F0-9]{4}-[a-fA-F0-9]{12}",
            required=True,
            privacy=Privacy.LOW,
        )
    )
    school_year: int | None = sif_field(
        spec=FieldSpec(wire="SchoolYear", scalar=Scalar.G_YEAR, required=True, privacy=Privacy.LOW)
    )
    local_id: str | None = sif_field(
        spec=FieldSpec(
            wire="LocalId", scalar=Scalar.NORMALIZED_STRING, required=True, privacy=Privacy.LOW
        )
    )
    short_name: str | None = sif_field(
        spec=FieldSpec(
            wire="ShortName", scalar=Scalar.NORMALIZED_STRING, required=True, privacy=Privacy.LOW
        )
    )
    long_name: str | None = sif_field(
        spec=FieldSpec(
            wire="LongName", scalar=Scalar.NORMALIZED_STRING, nillable=True, privacy=Privacy.LOW
        )
    )
    group_type: str | None = sif_field(
        spec=FieldSpec(
            wire="GroupType", scalar=Scalar.NORMALIZED_STRING, nillable=True, privacy=Privacy.LOW
        )
    )
    set: str | None = sif_field(
        spec=FieldSpec(
            wire="Set", scalar=Scalar.NORMALIZED_STRING, nillable=True, privacy=Privacy.LOW
        )
    )
    block: str | None = sif_field(
        spec=FieldSpec(
            wire="Block", scalar=Scalar.NORMALIZED_STRING, nillable=True, privacy=Privacy.LOW
        )
    )
    curriculum_level: str | None = sif_field(
        spec=FieldSpec(
            wire="CurriculumLevel",
            scalar=Scalar.NORMALIZED_STRING,
            nillable=True,
            privacy=Privacy.LOW,
        )
    )
    school_info_ref_id: str | None = sif_field(
        spec=FieldSpec(
            wire="SchoolInfoRefId",
            scalar=Scalar.TOKEN,
            pattern="[a-fA-F0-9]{8}-[a-fA-F0-9]{4}-[a-fA-F0-9]{4}-[a-fA-F0-9]{4}-[a-fA-F0-9]{12}",
            nillable=True,
            privacy=Privacy.LOW,
        )
    )
    school_local_id: str | None = sif_field(
        spec=FieldSpec(
            wire="SchoolLocalId",
            scalar=Scalar.NORMALIZED_STRING,
            nillable=True,
            privacy=Privacy.LOW,
        )
    )
    school_course_info_ref_id: str | None = sif_field(
        spec=FieldSpec(
            wire="SchoolCourseInfoRefId",
            scalar=Scalar.TOKEN,
            pattern="[a-fA-F0-9]{8}-[a-fA-F0-9]{4}-[a-fA-F0-9]{4}-[a-fA-F0-9]{4}-[a-fA-F0-9]{12}",
            nillable=True,
            privacy=Privacy.LOW,
        )
    )
    school_course_local_id: str | None = sif_field(
        spec=FieldSpec(
            wire="SchoolCourseLocalId",
            scalar=Scalar.NORMALIZED_STRING,
            nillable=True,
            privacy=Privacy.LOW,
        )
    )
    time_table_subject_ref_id: str | None = sif_field(
        spec=FieldSpec(
            wire="TimeTableSubjectRefId",
            scalar=Scalar.TOKEN,
            pattern="[a-fA-F0-9]{8}-[a-fA-F0-9]{4}-[a-fA-F0-9]{4}-[a-fA-F0-9]{4}-[a-fA-F0-9]{12}",
            nillable=True,
            privacy=Privacy.LOW,
        )
    )
    time_table_subject_local_id: str | None = sif_field(
        spec=FieldSpec(
            wire="TimeTableSubjectLocalId",
            scalar=Scalar.NORMALIZED_STRING,
            nillable=True,
            privacy=Privacy.LOW,
        )
    )
    semester: int | None = sif_field(
        spec=FieldSpec(
            wire="Semester", scalar=Scalar.UNSIGNED_INT, nillable=True, privacy=Privacy.LOW
        )
    )
    student_list: list[TeachingGroupStudent] | None = sif_field(
        spec=FieldSpec(
            wire="StudentList",
            model=TeachingGroupStudent,
            item="TeachingGroupStudent",
            items_required=True,
            nillable=True,
            privacy=Privacy.MEDIUM,
        )
    )
    teacher_list: list[TeachingGroupTeacher] | None = sif_field(
        spec=FieldSpec(
            wire="TeacherList",
            model=TeachingGroupTeacher,
            item="TeachingGroupTeacher",
            items_required=True,
            nillable=True,
            privacy=Privacy.MEDIUM,
        )
    )
    min_class_size: int | None = sif_field(
        spec=FieldSpec(
            wire="MinClassSize", scalar=Scalar.INTEGER, nillable=True, privacy=Privacy.LOW
        )
    )
    max_class_size: int | None = sif_field(
        spec=FieldSpec(
            wire="MaxClassSize", scalar=Scalar.INTEGER, nillable=True, privacy=Privacy.LOW
        )
    )
    teaching_group_period_list: list[TeachingGroupPeriod] | None = sif_field(
        spec=FieldSpec(
            wire="TeachingGroupPeriodList",
            model=TeachingGroupPeriod,
            item="TeachingGroupPeriod",
            items_required=True,
            nillable=True,
            privacy=Privacy.LOW,
        )
    )


@dataclass(slots=True, kw_only=True, repr=False)
class YearRange(SifModel):
    """SIF ``YearRange``.

    Year Span.

    Attributes:
        start: Lowest year in range.
        end: Highest year in range
    """

    start: YearLevel | None = sif_field(
        spec=FieldSpec(wire="Start", model=YearLevel, required=True)
    )
    end: YearLevel | None = sif_field(spec=FieldSpec(wire="End", model=YearLevel, required=True))


@dataclass(slots=True, kw_only=True, repr=False)
class WellbeingDocument(SifModel):
    """SIF ``WellbeingDocument``.

    Repeatable information of the location of any associated documents kept in relation. These
    include evidentiary documents, and action plans.

    Attributes:
        location: Location of Documentation.
        sensitivity: Sensitivity of Document to give an indication of the audience who should
            have access.
        url: URL if known.
        document_type: Type of Document - could be a 'Plan'.
        document_review_date: Document Review Date.
        document_description: What the document is and how it is related to the Student's
            Wellbeing.
    """

    location: str | None = sif_field(
        spec=FieldSpec(wire="Location", scalar=Scalar.STRING, required=True)
    )
    sensitivity: str | None = sif_field(
        spec=FieldSpec(wire="Sensitivity", scalar=Scalar.STRING, nillable=True)
    )
    url: str | None = sif_field(spec=FieldSpec(wire="URL", scalar=Scalar.TOKEN, nillable=True))
    document_type: str | None = sif_field(
        spec=FieldSpec(wire="DocumentType", scalar=Scalar.NORMALIZED_STRING, nillable=True)
    )
    document_review_date: dt.date | None = sif_field(
        spec=FieldSpec(wire="DocumentReviewDate", scalar=Scalar.DATE, nillable=True)
    )
    document_description: str | None = sif_field(
        spec=FieldSpec(wire="DocumentDescription", scalar=Scalar.NORMALIZED_STRING, nillable=True)
    )


@dataclass(slots=True, kw_only=True, repr=False)
class ArrivalSchool(SifModel):
    """SIF ``ArrivalSchool``.

    Details of a school to identify it as the school requesting details of a student in the
    Student Data Transfer Protocol.

    Attributes:
        acara_id: ACARA identifier for this school.
        name: Name of school.
        city: City where school is located.
    """

    acara_id: str | None = sif_field(
        spec=FieldSpec(wire="ACARAId", scalar=Scalar.NORMALIZED_STRING, nillable=True)
    )
    name: str | None = sif_field(
        spec=FieldSpec(wire="Name", scalar=Scalar.NORMALIZED_STRING, nillable=True)
    )
    city: str | None = sif_field(
        spec=FieldSpec(wire="City", scalar=Scalar.NORMALIZED_STRING, nillable=True)
    )


@dataclass(slots=True, kw_only=True, repr=False)
class DepartureSchool(SifModel):
    """SIF ``DepartureSchool``.

    Details of a school to identify as the school a student is departing from.

    Attributes:
        acara_id: ACARA identifier for this school.
        name: Name of school.
        city: City where school is located.
        state: State where school is located.
        sector: School sector.
        system: School system.
        started_at_school_date: First date the student was enrolled at this school if known.
        exit_date: Last date the student was enrolled at this school.
        school_contact_list: A list of contact persons associated with a school.
    """

    acara_id: str | None = sif_field(
        spec=FieldSpec(wire="ACARAId", scalar=Scalar.NORMALIZED_STRING, nillable=True)
    )
    name: str | None = sif_field(
        spec=FieldSpec(wire="Name", scalar=Scalar.NORMALIZED_STRING, required=True)
    )
    city: str | None = sif_field(
        spec=FieldSpec(wire="City", scalar=Scalar.NORMALIZED_STRING, required=True)
    )
    state: codes.StateTerritoryCode | str | None = sif_field(
        spec=FieldSpec(
            wire="State",
            scalar=Scalar.TOKEN,
            code=codes.StateTerritoryCode,
            open_code=True,
            nillable=True,
        )
    )
    sector: codes.SchoolSectorCode | str | None = sif_field(
        spec=FieldSpec(
            wire="Sector", scalar=Scalar.TOKEN, code=codes.SchoolSectorCode, nillable=True
        )
    )
    system: codes.SchoolSystem | str | None = sif_field(
        spec=FieldSpec(wire="System", scalar=Scalar.TOKEN, code=codes.SchoolSystem, nillable=True)
    )
    started_at_school_date: dt.date | None = sif_field(
        spec=FieldSpec(wire="StartedAtSchoolDate", scalar=Scalar.DATE, nillable=True)
    )
    exit_date: dt.date | None = sif_field(
        spec=FieldSpec(wire="ExitDate", scalar=Scalar.DATE, nillable=True)
    )
    school_contact_list: list[SchoolContact] | None = sif_field(
        spec=FieldSpec(
            wire="SchoolContactList",
            model=SchoolContact,
            item="SchoolContact",
            items_required=True,
            required=True,
        )
    )


@dataclass(slots=True, kw_only=True, repr=False)
class PreviousSchool(SifModel):
    """SIF ``PreviousSchool``.

    Truncated details of a school to identify it in the context of a departing student.

    Attributes:
        acara_id: ACARA identifier for this school.
        name: Name of school.
        city: City where school is located.
        state: State where school is located.
        sector: School sector.
        system: School system.
        exit_reason: Reasons for student leaving previous school.
    """

    acara_id: str | None = sif_field(
        spec=FieldSpec(wire="ACARAId", scalar=Scalar.NORMALIZED_STRING, nillable=True)
    )
    name: str | None = sif_field(
        spec=FieldSpec(wire="Name", scalar=Scalar.NORMALIZED_STRING, required=True)
    )
    city: str | None = sif_field(
        spec=FieldSpec(wire="City", scalar=Scalar.NORMALIZED_STRING, required=True)
    )
    state: codes.StateTerritoryCode | str | None = sif_field(
        spec=FieldSpec(
            wire="State",
            scalar=Scalar.TOKEN,
            code=codes.StateTerritoryCode,
            open_code=True,
            nillable=True,
        )
    )
    sector: codes.SchoolSectorCode | str | None = sif_field(
        spec=FieldSpec(
            wire="Sector", scalar=Scalar.TOKEN, code=codes.SchoolSectorCode, nillable=True
        )
    )
    system: codes.SchoolSystem | str | None = sif_field(
        spec=FieldSpec(wire="System", scalar=Scalar.TOKEN, code=codes.SchoolSystem, nillable=True)
    )
    exit_reason: str | None = sif_field(
        spec=FieldSpec(wire="ExitReason", scalar=Scalar.NORMALIZED_STRING, nillable=True)
    )


@dataclass(slots=True, kw_only=True, repr=False)
class DomainScoreSDTN(SifModel):
    """SIF ``DomainScoreSDTN``.

    NAPLAN Domain Score container for Student Data Transfer Note, in which all elements are
    optional.

    Attributes:
        raw_score: Raw Total score across all Marked Student Responses for the Domain.
        scaled_score_value: Weighted Likelihood Estimate for Domain, commonly known as scaled
            score.
        scaled_score_logit_value: Student ability for Domain in logits at 0.5 probability level.
        scaled_score_standard_error: Standard Error for Domain Scaled Score for this student.
        scaled_score_logit_standard_error: Standard Error for Domain Scaled Score for this
            student in logits.
        student_domain_band: The integer value of the performance band that the student's score
            is in for the NAP test domain.
        student_proficiency: The Skill Progression Level that the student's score is in for the
            NAP test domain.
        plausible_scaled_value_list: List of Plausible values used for reporting to determine
            cut off points, there are 5 per student per domain.
    """

    raw_score: Decimal | None = sif_field(
        spec=FieldSpec(wire="RawScore", scalar=Scalar.DECIMAL, nillable=True)
    )
    scaled_score_value: Decimal | None = sif_field(
        spec=FieldSpec(wire="ScaledScoreValue", scalar=Scalar.DECIMAL, nillable=True)
    )
    scaled_score_logit_value: Decimal | None = sif_field(
        spec=FieldSpec(wire="ScaledScoreLogitValue", scalar=Scalar.DECIMAL, nillable=True)
    )
    scaled_score_standard_error: Decimal | None = sif_field(
        spec=FieldSpec(wire="ScaledScoreStandardError", scalar=Scalar.DECIMAL, nillable=True)
    )
    scaled_score_logit_standard_error: Decimal | None = sif_field(
        spec=FieldSpec(wire="ScaledScoreLogitStandardError", scalar=Scalar.DECIMAL, nillable=True)
    )
    student_domain_band: int | None = sif_field(
        spec=FieldSpec(wire="StudentDomainBand", scalar=Scalar.INTEGER, nillable=True)
    )
    student_proficiency: str | None = sif_field(
        spec=FieldSpec(wire="StudentProficiency", scalar=Scalar.NORMALIZED_STRING, nillable=True)
    )
    plausible_scaled_value_list: list[Decimal] | None = sif_field(
        spec=FieldSpec(
            wire="PlausibleScaledValueList",
            scalar=Scalar.DECIMAL,
            item="PlausibleScaledValue",
            nillable=True,
        )
    )


@dataclass(slots=True, kw_only=True, repr=False)
class NAPLANScoreWithYears(SifModel):
    """SIF ``NAPLANScoreWithYears``.

    A NAPLAN score associated with a student and a domain from a single assessment cycle,
    enriched by test level and year of testing. If the year of testing is not given, the most
    recent year of testing is assumed.

    Attributes:
        domain: Domain of the NAP test undertaken.
        participation_code: Participation status of the student for the NAP test.
        domain_score: Overall score received in the NAP test. Contents are not populated if this
            is an empty object (sanctioned abandonment or refusal).
        test_level: Values: 3, 5, 7, 9. The test level that the student had registered for.
        test_year: Year that testing took place, e.g. 2017.
    """

    domain: codes.NAPTestDomain | str | None = sif_field(
        spec=FieldSpec(wire="Domain", scalar=Scalar.TOKEN, code=codes.NAPTestDomain, required=True)
    )
    participation_code: codes.NAPParticipationCode | str | None = sif_field(
        spec=FieldSpec(
            wire="ParticipationCode",
            scalar=Scalar.TOKEN,
            code=codes.NAPParticipationCode,
            nillable=True,
        )
    )
    domain_score: DomainScoreSDTN | None = sif_field(
        spec=FieldSpec(wire="DomainScore", model=DomainScoreSDTN, nillable=True)
    )
    test_level: YearLevel | None = sif_field(
        spec=FieldSpec(wire="TestLevel", model=YearLevel, nillable=True)
    )
    test_year: int | None = sif_field(
        spec=FieldSpec(wire="TestYear", scalar=Scalar.G_YEAR, nillable=True)
    )


@dataclass(slots=True, kw_only=True, repr=False)
class NCCD(SifModel):
    """SIF ``NCCD``.

    Disability assessment for a student from the Nationally Consistent Collection of Data.

    Attributes:
        level_of_adjustment: Level of adjustment required for a student.
        category_of_disability: Nominal category of disability for a student. If multiple
            categories were considered, this is the category with the highest level of
            adjustment, which the student assessment is classified under. At least one of
            CategoryOfDisability or DisabilityCategoryConsideredList must be present.
        disability_category_considered_list: Categories of disability considered for a student
            in the NCCD assessment.
        date_of_assessment: Date that the assessment was made.
    """

    level_of_adjustment: codes.NCCDAdjustment | str | None = sif_field(
        spec=FieldSpec(
            wire="LevelOfAdjustment", scalar=Scalar.TOKEN, code=codes.NCCDAdjustment, required=True
        )
    )
    category_of_disability: codes.NCCDDisability | str | None = sif_field(
        spec=FieldSpec(
            wire="CategoryOfDisability",
            scalar=Scalar.TOKEN,
            code=codes.NCCDDisability,
            nillable=True,
        )
    )
    disability_category_considered_list: list[codes.NCCDDisability | str] | None = sif_field(
        spec=FieldSpec(
            wire="DisabilityCategoryConsideredList",
            scalar=Scalar.TOKEN,
            code=codes.NCCDDisability,
            item="DisabilityCategoryConsidered",
            items_required=True,
            nillable=True,
        )
    )
    date_of_assessment: dt.date | None = sif_field(
        spec=FieldSpec(wire="DateOfAssessment", scalar=Scalar.DATE, nillable=True)
    )


@dataclass(slots=True, kw_only=True, repr=False)
class STDNSupportNeeds(SifModel):
    """SIF ``STDNSupportNeeds``.

    Flags for support needs in the Student Data Transfer Note.

    Attributes:
        negotiated_curriculum_plan: Does the student have a negotiated curriculum plan.
        adjusted_education_program: Does the student have an adjusted education program.
        career_guidance_file_held: Is a career guidance file held for the student.
        school_counsellor_file_held: Is a school counsellor or psychologist file held for the
            student.
        other_learning_support: Does the student have other learning support needs.
        other_learning_support_text: What are the other learning support needs for the student.
        accelerated_program: Is the student in an accelerated learning program.
        young_carers_role: Is the student a carer of other family members.
    """

    negotiated_curriculum_plan: codes.YesOrNoCategory | str | None = sif_field(
        spec=FieldSpec(
            wire="NegotiatedCurriculumPlan",
            scalar=Scalar.TOKEN,
            code=codes.YesOrNoCategory,
            nillable=True,
        )
    )
    adjusted_education_program: codes.YesOrNoCategory | str | None = sif_field(
        spec=FieldSpec(
            wire="AdjustedEducationProgram",
            scalar=Scalar.TOKEN,
            code=codes.YesOrNoCategory,
            nillable=True,
        )
    )
    career_guidance_file_held: codes.YesOrNoCategory | str | None = sif_field(
        spec=FieldSpec(
            wire="CareerGuidanceFileHeld",
            scalar=Scalar.TOKEN,
            code=codes.YesOrNoCategory,
            nillable=True,
        )
    )
    school_counsellor_file_held: codes.YesOrNoCategory | str | None = sif_field(
        spec=FieldSpec(
            wire="SchoolCounsellorFileHeld",
            scalar=Scalar.TOKEN,
            code=codes.YesOrNoCategory,
            nillable=True,
        )
    )
    other_learning_support: codes.YesOrNoCategory | str | None = sif_field(
        spec=FieldSpec(
            wire="OtherLearningSupport",
            scalar=Scalar.TOKEN,
            code=codes.YesOrNoCategory,
            nillable=True,
        )
    )
    other_learning_support_text: str | None = sif_field(
        spec=FieldSpec(
            wire="OtherLearningSupportText", scalar=Scalar.NORMALIZED_STRING, nillable=True
        )
    )
    accelerated_program: codes.YesOrNoCategory | str | None = sif_field(
        spec=FieldSpec(
            wire="AcceleratedProgram",
            scalar=Scalar.TOKEN,
            code=codes.YesOrNoCategory,
            nillable=True,
        )
    )
    young_carers_role: codes.YesOrNoCategory | str | None = sif_field(
        spec=FieldSpec(
            wire="YoungCarersRole", scalar=Scalar.TOKEN, code=codes.YesOrNoCategory, nillable=True
        )
    )


@dataclass(slots=True, kw_only=True, repr=False)
class EducationalAssessment(SifModel):
    """SIF ``EducationalAssessment``.

    An educational assessment that a student has undertaken.

    Attributes:
        name: Name of assessment.
        content: Results of assessment.
    """

    name: str | None = sif_field(
        spec=FieldSpec(wire="Name", scalar=Scalar.NORMALIZED_STRING, required=True)
    )
    content: str | None = sif_field(
        spec=FieldSpec(wire="Content", scalar=Scalar.NORMALIZED_STRING, nillable=True)
    )


@dataclass(slots=True, kw_only=True, repr=False)
class STDNGrade(SifModel):
    """SIF ``STDNGrade``.

    Grade received by student.

    Attributes:
        subject: The scope of the StudentGrade; e.g. subject matter. Should be used if no
            TeachingGroup is associated with the grade.
        learning_area: Learning area against which the grade was given.
        grade: Overall grade that the student has received.
    """

    subject: str | None = sif_field(
        spec=FieldSpec(wire="Subject", scalar=Scalar.NORMALIZED_STRING, nillable=True)
    )
    learning_area: ACStrandSubjectArea | None = sif_field(
        spec=FieldSpec(wire="LearningArea", model=ACStrandSubjectArea, required=True)
    )
    grade: Grade | None = sif_field(spec=FieldSpec(wire="Grade", model=Grade, required=True))


@dataclass(slots=True, kw_only=True, repr=False)
class STDNAttachment(SifModel):
    """SIF ``STDNAttachment``.

    Description of a file attachment to the Student Data Transfer Note.

    Attributes:
        file_name: File name of the attachment.
        field: Which field of the Student Data Transfer Note this attachment relates to. For the
            time being, left as free text.
        description: Reason for including this attachment with the Student Data Transfer Note.
    """

    file_name: str | None = sif_field(
        spec=FieldSpec(wire="FileName", scalar=Scalar.TOKEN, required=True)
    )
    field: str | None = sif_field(
        spec=FieldSpec(wire="Field", scalar=Scalar.NORMALIZED_STRING, nillable=True)
    )
    description: str | None = sif_field(
        spec=FieldSpec(
            wire="Description", scalar=Scalar.NORMALIZED_STRING, nillable=True, privacy=Privacy.LOW
        )
    )


@dataclass(slots=True, kw_only=True, repr=False)
class Medication(SifModel):
    """SIF ``Medication``.

    Attributes:
        medication_name: Name of medication required for the student.
        dosage: Dosage and strength of medication required for the student.
        frequency: Frequency of Administration.
        administration_information: Information about how the medication is to be administered.
        method: Method of administration.
    """

    medication_name: str | None = sif_field(
        spec=FieldSpec(wire="MedicationName", scalar=Scalar.STRING, nillable=True)
    )
    dosage: str | None = sif_field(
        spec=FieldSpec(wire="Dosage", scalar=Scalar.STRING, nillable=True)
    )
    frequency: str | None = sif_field(
        spec=FieldSpec(wire="Frequency", scalar=Scalar.STRING, nillable=True)
    )
    administration_information: str | None = sif_field(
        spec=FieldSpec(wire="AdministrationInformation", scalar=Scalar.STRING, nillable=True)
    )
    method: str | None = sif_field(
        spec=FieldSpec(wire="Method", scalar=Scalar.STRING, nillable=True)
    )


@dataclass(slots=True, kw_only=True, repr=False)
class WellbeingEventCategory(SifModel):
    """SIF ``WellbeingEventCategory``.

    Category of event.

    Attributes:
        event_category: Category of event.
        wellbeing_event_sub_category_list: List of sub-categories of the WellbeingEvent. Most
            likely to be locally defined.
    """

    event_category: codes.EventCategory | str | None = sif_field(
        spec=FieldSpec(
            wire="EventCategory",
            scalar=Scalar.STRING,
            code=codes.EventCategory,
            open_code=True,
            required=True,
        )
    )
    wellbeing_event_sub_category_list: list[codes.EventSubCategory | str] | None = sif_field(
        spec=FieldSpec(
            wire="WellbeingEventSubCategoryList",
            scalar=Scalar.STRING,
            code=codes.EventSubCategory,
            open_code=True,
            item="WellbeingEventSubCategory",
            items_required=True,
            nillable=True,
        )
    )


@dataclass(slots=True, kw_only=True, repr=False)
class WellbeingEventLocationDetails(SifModel):
    """SIF ``WellbeingEventLocationDetails``.

    Container for the location details of a WellbeingEvent.

    Attributes:
        event_location: Categorisation of location of Wellbeing event.
        class_: If the event happened during a class, - Subject or Class the event occurred in.
            Free text for additional info if required.
        further_location_notes: More information if required about the location.
    """

    event_location: codes.WellbeingEventLocation | str | None = sif_field(
        spec=FieldSpec(
            wire="EventLocation",
            scalar=Scalar.TOKEN,
            code=codes.WellbeingEventLocation,
            required=True,
        )
    )
    class_: str | None = sif_field(
        spec=FieldSpec(wire="Class", scalar=Scalar.STRING, nillable=True)
    )
    further_location_notes: str | None = sif_field(
        spec=FieldSpec(wire="FurtherLocationNotes", scalar=Scalar.STRING, nillable=True)
    )


@dataclass(slots=True, kw_only=True, repr=False)
class PersonInvolvementPersonRefId(SifModel):
    """SIF ``PersonInvolvementPersonRefId``.

    The RefId of the Person involved in the event, can be supplied if the Person is already a
    staff, student or student contact.

    Attributes:
        sif_ref_object: The type of SIF object that the PersonRefId attribute identifies.
        value: The text of the element.
    """

    sif_ref_object: codes.PersonInvolvementPersonRefIdSifRefObject | str | None = sif_field(
        spec=FieldSpec(
            wire="SIF_RefObject",
            scalar=Scalar.TOKEN,
            code=codes.PersonInvolvementPersonRefIdSifRefObject,
            kind=Kind.ATTRIBUTE,
            required=True,
        )
    )
    value: str | None = sif_field(
        spec=FieldSpec(
            wire="",
            scalar=Scalar.TOKEN,
            pattern="[a-fA-F0-9]{8}-[a-fA-F0-9]{4}-[a-fA-F0-9]{4}-[a-fA-F0-9]{4}-[a-fA-F0-9]{12}",
            kind=Kind.TEXT,
            required=True,
        )
    )


@dataclass(slots=True, kw_only=True, repr=False)
class PersonInvolvement(SifModel):
    """SIF ``PersonInvolvement``.

    A person (additional to the student) involved in a Wellbeing event/response where required
    to be known.

    Attributes:
        person_ref_id: The RefId of the Person involved in the event, can be supplied if the
            Person is already a staff, student or student contact.
        short_name: Optional free text name for a person, usually only used where the person
            does not have a personal record with a RefId.
        how_involved: Optional free text detailing involvement.
    """

    person_ref_id: PersonInvolvementPersonRefId | None = sif_field(
        spec=FieldSpec(wire="PersonRefId", model=PersonInvolvementPersonRefId, nillable=True)
    )
    short_name: str | None = sif_field(
        spec=FieldSpec(wire="ShortName", scalar=Scalar.STRING, nillable=True)
    )
    how_involved: str | None = sif_field(
        spec=FieldSpec(wire="HowInvolved", scalar=Scalar.STRING, nillable=True)
    )


@dataclass(slots=True, kw_only=True, repr=False)
class FollowUpAction(SifModel):
    """SIF ``FollowUpAction``.

    Repeatable Follow Up Action.

    Attributes:
        wellbeing_response_ref_id: The RefId of a WellbeingResponse Object if it exists.
        follow_up_details: Optional free text to outline follow up.
        follow_up_action_category: Category of Action - typing locally defined.
        date: Date of follow up.
    """

    wellbeing_response_ref_id: str | None = sif_field(
        spec=FieldSpec(
            wire="WellbeingResponseRefId",
            scalar=Scalar.TOKEN,
            pattern="[a-fA-F0-9]{8}-[a-fA-F0-9]{4}-[a-fA-F0-9]{4}-[a-fA-F0-9]{4}-[a-fA-F0-9]{12}",
            nillable=True,
        )
    )
    follow_up_details: str | None = sif_field(
        spec=FieldSpec(wire="FollowUpDetails", scalar=Scalar.STRING, nillable=True)
    )
    follow_up_action_category: str | None = sif_field(
        spec=FieldSpec(wire="FollowUpActionCategory", scalar=Scalar.STRING, nillable=True)
    )
    date: dt.date | None = sif_field(spec=FieldSpec(wire="Date", scalar=Scalar.DATE, nillable=True))


@dataclass(slots=True, kw_only=True, repr=False)
class Withdrawal(SifModel):
    """SIF ``Withdrawal``.

    Repeatable Withdrawal.

    Attributes:
        withdrawal_date: Date of withdrawal.
        withdrawal_start_time: Start time of the Withdrawal on that day.
        withdrawal_end_time: End time of the Withdrawal on that day.
        time_table_subject_ref_id: The GUID of an associated TimeTableSubject Object if there is
            one.
        scheduled_activity_ref_id: The GUID of an associated ScheduledActivity Object if there
            is one.
        time_table_cell_ref_id: The GUID of an associated TimeTableCell Object if there is one.
    """

    withdrawal_date: dt.date | None = sif_field(
        spec=FieldSpec(wire="WithdrawalDate", scalar=Scalar.DATE, required=True)
    )
    withdrawal_start_time: dt.time | None = sif_field(
        spec=FieldSpec(wire="WithdrawalStartTime", scalar=Scalar.TIME, nillable=True)
    )
    withdrawal_end_time: dt.time | None = sif_field(
        spec=FieldSpec(wire="WithdrawalEndTime", scalar=Scalar.TIME, nillable=True)
    )
    time_table_subject_ref_id: str | None = sif_field(
        spec=FieldSpec(
            wire="TimeTableSubjectRefId",
            scalar=Scalar.TOKEN,
            pattern="[a-fA-F0-9]{8}-[a-fA-F0-9]{4}-[a-fA-F0-9]{4}-[a-fA-F0-9]{4}-[a-fA-F0-9]{12}",
            nillable=True,
        )
    )
    scheduled_activity_ref_id: str | None = sif_field(
        spec=FieldSpec(
            wire="ScheduledActivityRefId",
            scalar=Scalar.TOKEN,
            pattern="[a-fA-F0-9]{8}-[a-fA-F0-9]{4}-[a-fA-F0-9]{4}-[a-fA-F0-9]{4}-[a-fA-F0-9]{12}",
            nillable=True,
        )
    )
    time_table_cell_ref_id: str | None = sif_field(
        spec=FieldSpec(
            wire="TimeTableCellRefId",
            scalar=Scalar.TOKEN,
            pattern="[a-fA-F0-9]{8}-[a-fA-F0-9]{4}-[a-fA-F0-9]{4}-[a-fA-F0-9]{4}-[a-fA-F0-9]{12}",
            nillable=True,
        )
    )


@dataclass(slots=True, kw_only=True, repr=False)
class SuspensionContainer(SifModel):
    """SIF ``SuspensionContainer``.

    Container for details of a Removal/Suspension.

    Attributes:
        suspension_category: Categorisation of a Suspension record to fall into, In School,
            Withdrawal, Expulsion/Exclusion etc. In School is usually NOT formally recognised by
            a jurisdiction but managed at a school level where the student is temporarily
            withdrawn from normal classes. Expulsion/Exclusion may mean the student's attendance
            at a school is terminated.
        suspension_notes: Notes about the Suspension.
        withdrawal_time_list: A List of the times where a student is to be removed or withdrawn
            partially for particular times in a week within the Start and End dates of the
            Response.
        duration: The duration of a Suspension in days 0.00 - X.xx. (Half Day = 0.5, Full Day =
            1.0 or the percentage of any day.) Must be provided for a Suspension when known.
        advisement_date: The date parent/carers were officially notified.
        resolution_meeting_time: The date and time at which a meeting with the student's
            parents/carers was held to resolve the Suspension.
        resolution_notes: Comments about how the Suspension has been resolved, including any
            reparative actions the student needs to take.
        early_return_date: The date at which the student was permitted to return to school
            earlier than the agreed duration would have allowed.
        status: Current Status.
    """

    suspension_category: codes.SuspensionCategory | str | None = sif_field(
        spec=FieldSpec(
            wire="SuspensionCategory",
            scalar=Scalar.TOKEN,
            code=codes.SuspensionCategory,
            required=True,
        )
    )
    suspension_notes: str | None = sif_field(
        spec=FieldSpec(wire="SuspensionNotes", scalar=Scalar.STRING, nillable=True)
    )
    withdrawal_time_list: list[Withdrawal] | None = sif_field(
        spec=FieldSpec(
            wire="WithdrawalTimeList",
            model=Withdrawal,
            item="Withdrawal",
            items_required=True,
            nillable=True,
        )
    )
    duration: Decimal | None = sif_field(
        spec=FieldSpec(wire="Duration", scalar=Scalar.DECIMAL, nillable=True)
    )
    advisement_date: dt.date | None = sif_field(
        spec=FieldSpec(wire="AdvisementDate", scalar=Scalar.DATE, nillable=True)
    )
    resolution_meeting_time: dt.datetime | None = sif_field(
        spec=FieldSpec(wire="ResolutionMeetingTime", scalar=Scalar.DATE_TIME, nillable=True)
    )
    resolution_notes: str | None = sif_field(
        spec=FieldSpec(wire="ResolutionNotes", scalar=Scalar.STRING, nillable=True)
    )
    early_return_date: dt.date | None = sif_field(
        spec=FieldSpec(wire="EarlyReturnDate", scalar=Scalar.DATE, nillable=True)
    )
    status: codes.WellbeingStatus | str | None = sif_field(
        spec=FieldSpec(
            wire="Status", scalar=Scalar.TOKEN, code=codes.WellbeingStatus, nillable=True
        )
    )


@dataclass(slots=True, kw_only=True, repr=False)
class DetentionContainer(SifModel):
    """SIF ``DetentionContainer``.

    Container for details of a Detention.

    Attributes:
        detention_category: Categorisation of a Detention.
        detention_date: Date of the detention.
        detention_location: Eventually to be typed for initial draft will be string to try and
            determine a valid code set.
        detention_notes: Any notes that can be provided regarding the need/response that led to
            the detention.
        status: Current Status.
    """

    detention_category: codes.DetentionCategory | str | None = sif_field(
        spec=FieldSpec(
            wire="DetentionCategory",
            scalar=Scalar.TOKEN,
            code=codes.DetentionCategory,
            required=True,
        )
    )
    detention_date: dt.date | None = sif_field(
        spec=FieldSpec(wire="DetentionDate", scalar=Scalar.DATE, nillable=True)
    )
    detention_location: str | None = sif_field(
        spec=FieldSpec(wire="DetentionLocation", scalar=Scalar.STRING, nillable=True)
    )
    detention_notes: str | None = sif_field(
        spec=FieldSpec(wire="DetentionNotes", scalar=Scalar.STRING, nillable=True)
    )
    status: codes.WellbeingStatus | str | None = sif_field(
        spec=FieldSpec(
            wire="Status", scalar=Scalar.TOKEN, code=codes.WellbeingStatus, nillable=True
        )
    )


@dataclass(slots=True, kw_only=True, repr=False)
class WellbeingPlan(SifModel):
    """SIF ``WellbeingPlan``.

    Repeatable Plan information.

    Attributes:
        personalised_plan_ref_id: The GUID of a PersonalisedPlan Object if it exists and it can
            be provided.
        plan_notes: Any notes that can be provided regarding the need that led to the plan.
    """

    personalised_plan_ref_id: str | None = sif_field(
        spec=FieldSpec(
            wire="PersonalisedPlanRefId",
            scalar=Scalar.TOKEN,
            pattern="[a-fA-F0-9]{8}-[a-fA-F0-9]{4}-[a-fA-F0-9]{4}-[a-fA-F0-9]{4}-[a-fA-F0-9]{12}",
            nillable=True,
        )
    )
    plan_notes: str | None = sif_field(
        spec=FieldSpec(wire="PlanNotes", scalar=Scalar.STRING, nillable=True)
    )


@dataclass(slots=True, kw_only=True, repr=False)
class PlanRequiredContainer(SifModel):
    """SIF ``PlanRequiredContainer``.

    Container for Information outlining details of a possible Plan. A Personalised Plan will be
    referenced by a separate Object.

    Attributes:
        plan_required_list: List to contain information of any plans that may eventuate.
        status: Current Status.
    """

    plan_required_list: list[WellbeingPlan] | None = sif_field(
        spec=FieldSpec(wire="PlanRequiredList", model=WellbeingPlan, item="Plan", nillable=True)
    )
    status: codes.WellbeingStatus | str | None = sif_field(
        spec=FieldSpec(
            wire="Status", scalar=Scalar.TOKEN, code=codes.WellbeingStatus, nillable=True
        )
    )


@dataclass(slots=True, kw_only=True, repr=False)
class AwardContainer(SifModel):
    """SIF ``AwardContainer``.

    Container for details of an Award, where this response was in relation to a particular
    Award.

    Attributes:
        award_date: Date when to be awarded.
        award_type: Type of Award.
        award_description: Description of the Award.
        award_notes: Any comments/notes associated with the Award.
        status: Current Status.
    """

    award_date: dt.date | None = sif_field(
        spec=FieldSpec(wire="AwardDate", scalar=Scalar.DATE, nillable=True)
    )
    award_type: str | None = sif_field(
        spec=FieldSpec(wire="AwardType", scalar=Scalar.STRING, nillable=True)
    )
    award_description: str | None = sif_field(
        spec=FieldSpec(wire="AwardDescription", scalar=Scalar.STRING, nillable=True)
    )
    award_notes: str | None = sif_field(
        spec=FieldSpec(wire="AwardNotes", scalar=Scalar.STRING, nillable=True)
    )
    status: codes.WellbeingStatus | str | None = sif_field(
        spec=FieldSpec(
            wire="Status", scalar=Scalar.TOKEN, code=codes.WellbeingStatus, nillable=True
        )
    )


@dataclass(slots=True, kw_only=True, repr=False)
class OtherWellbeingResponseContainer(SifModel):
    """SIF ``OtherWellbeingResponseContainer``.

    Container for details of any other response that can not be classified by previous types.

    Attributes:
        other_response_date: Date of the other response
        other_response_type: Details of any other response that can not be classified by
            previous types.
        other_response_description: Description of the other response.
        other_response_notes: Any comments/notes associated with the other response.
        status: Current Status.
    """

    other_response_date: dt.date | None = sif_field(
        spec=FieldSpec(wire="OtherResponseDate", scalar=Scalar.DATE, nillable=True)
    )
    other_response_type: str | None = sif_field(
        spec=FieldSpec(wire="OtherResponseType", scalar=Scalar.STRING, nillable=True)
    )
    other_response_description: str | None = sif_field(
        spec=FieldSpec(wire="OtherResponseDescription", scalar=Scalar.STRING, nillable=True)
    )
    other_response_notes: str | None = sif_field(
        spec=FieldSpec(wire="OtherResponseNotes", scalar=Scalar.STRING, nillable=True)
    )
    status: codes.WellbeingStatus | str | None = sif_field(
        spec=FieldSpec(
            wire="Status", scalar=Scalar.TOKEN, code=codes.WellbeingStatus, nillable=True
        )
    )
