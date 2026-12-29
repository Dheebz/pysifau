# GENERATED FILE. DO NOT EDIT. Run: uv run python -m tools.generate
# Source: SIF AU 3.6.4, SHA256SUMS hash:
# f791666f84a672c7e295aebfa069c3c2f72a4c7666a8ad0861f8e0fb91446685
"""SIF AU types: school info."""

from __future__ import annotations

import datetime as dt
from dataclasses import dataclass
from decimal import Decimal
from typing import ClassVar

from pysifau import codes
from pysifau._runtime.fields import FieldSpec, Kind, Privacy, sif_field
from pysifau._runtime.model import SifModel, SifObject
from pysifau._runtime.scalars import Scalar
from pysifau.models.common import (
    Address,
    CampusContainer,
    Email,
    LocalCode,
    OtherId,
    PhoneNumber,
    PrincipalInfo,
    SchoolContact,
    SifExtendedElement,
    SifMetadata,
    TotalEnrollments,
    YearLevel,
    YearLevelEnrollment,
)


@dataclass(slots=True, kw_only=True, repr=False)
class OtherLEA(SifModel):
    """SIF ``OtherLEA``.

    The ID (GUID) of another related education agency, such as a regional service agency.

    Attributes:
        sif_ref_object: The name of the object reference.
        value: The text of the element.
    """

    sif_ref_object: codes.OtherLEASifRefObject | str | None = sif_field(
        spec=FieldSpec(
            wire="SIF_RefObject",
            scalar=Scalar.TOKEN,
            code=codes.OtherLEASifRefObject,
            kind=Kind.ATTRIBUTE,
            required=True,
            privacy=Privacy.LOW,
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
class SchoolInfo(SifObject):
    """SIF ``SchoolInfo``.

    This object contains information about the school or campus.

    Attributes:
        ref_id: The GUID that identifies this school.
        local_id: The locally-assigned identifier for this school.
        state_province_id: The state-assigned identifier for this school.
        commonwealth_id: Commonwealth identifier for this school/campus.
        parent_commonwealth_id: Commonwealth identifier for the parent school to this campus.
            Used to differentiate the original Australian Government school identifiers, which
            applied to school locations, from the new Australian Government school identifiers
            as of 2021, which only apply to schools.
        acara_id: ACARA identifier for this school/campus.
        acecqa_service_id: ACECQA Service identifier for this school/centre, acting as a
            childcare service.
        acecqa_provider_id: ACECQA identifier for the provider responsible for this childcare
            service.
        early_childhood_provider_name: Name of the provider responsible for this childcare
            service.
        other_id_list: Lists all "other" identifiers associated with the school.
        school_name: Name of school/campus.
        lea_info_ref_id: The ID (GUID) that references the school district of which this school
            is a member.
        other_lea: The ID (GUID) of another related education agency, such as a regional service
            agency.
        school_district: The school district of which this school/campus is a member. Equivalent
            to DEECD Region.
        school_district_local_id: The school district Local ID. This should be the same as the
            LocalId in the LEAInfo if LEAInfo details are supplied.
        school_type: An indication of the level of the educational institution.
        school_focus_list: List containing the education focus codes of the campus/school.
        early_childhood_provider_type: Type of provider responsible for this childcare service.
        school_url: URL for the school.
        school_email_list: List of contact emails for the school.
        principal_info: Information about the campus or school principal.
        school_contact_list: A list of contact persons associated with a school.
        address_list: The school's addresses.
        phone_number_list: The school's phone numbers.
        session_type: Code that specifies the session type.
        year_levels: List of year levels offered by the school.
        aria: Accessibility/Remoteness Indicator of Australia.
        operational_status: Operational condition of a school.
        federal_electorate: Australian Federal Electorate.
        campus: Optional campus details.
        school_sector: (Government, or Non-Government).
        independent_school: Indicator as to whether school is an independent school (as opposed
            to government or catholic school).
        non_gov_systemic_status: Used to clarify a non-government school's systemic status.
            Either Systemic or Non-Systemic.
        system: System if a systemic school.
        religious_affiliation: Religious affiliation (if any).
        school_geographic_location: School Location
        local_government_area: LocalGovernmentArea that that school/campus is located in.
        jurisdiction_lower_house: Lower House area that the school/campus belongs to.
        sla: Statistical Local Area that the school/campus belongs to. Legacy element, uses the
            Australian Bureau of Statistics' Australian Standard Geographical Classification.
        school_co_ed_status: Gender of student population.
        boarding_school_status: Is this school a Boarding School?
        year_level_enrollment_list: Container for number of students enrolled per year level.
        total_enrollments: Optional School/Campus enrolments.
        entity_open: Opening date of entity.
        entity_close: Closing date of entity. This element is allowed to be omitted and/or null.
        school_group_list: List of Local identifiers used to identify a loosely connected group
            of schools. E.g. Yarra Valley Cluster.
        school_time_zone: An optional placeholder for a school's time zone.
        local_code_list: SIF ``LocalCodeList``.
        sif_metadata: SIF ``SIF_Metadata``.
        sif_extended_elements: SIF ``SIF_ExtendedElements``.
    """

    sif_name: ClassVar[str] = "SchoolInfo"
    sif_collection: ClassVar[str] = "SchoolInfos"
    sif_privacy: ClassVar[Privacy] = Privacy.LOW
    ref_id: str | None = sif_field(
        spec=FieldSpec(
            wire="RefId",
            scalar=Scalar.TOKEN,
            pattern="[a-fA-F0-9]{8}-[a-fA-F0-9]{4}-[a-fA-F0-9]{4}-[a-fA-F0-9]{4}-[a-fA-F0-9]{12}",
            kind=Kind.ATTRIBUTE,
            required=True,
            privacy=Privacy.LOW,
        )
    )
    local_id: str | None = sif_field(
        spec=FieldSpec(
            wire="LocalId", scalar=Scalar.NORMALIZED_STRING, nillable=True, privacy=Privacy.LOW
        )
    )
    state_province_id: str | None = sif_field(
        spec=FieldSpec(
            wire="StateProvinceId",
            scalar=Scalar.NORMALIZED_STRING,
            nillable=True,
            privacy=Privacy.LOW,
        )
    )
    commonwealth_id: str | None = sif_field(
        spec=FieldSpec(
            wire="CommonwealthId",
            scalar=Scalar.NORMALIZED_STRING,
            nillable=True,
            privacy=Privacy.LOW,
        )
    )
    parent_commonwealth_id: str | None = sif_field(
        spec=FieldSpec(
            wire="ParentCommonwealthId",
            scalar=Scalar.NORMALIZED_STRING,
            nillable=True,
            privacy=Privacy.LOW,
        )
    )
    acara_id: str | None = sif_field(
        spec=FieldSpec(
            wire="ACARAId", scalar=Scalar.NORMALIZED_STRING, nillable=True, privacy=Privacy.LOW
        )
    )
    acecqa_service_id: str | None = sif_field(
        spec=FieldSpec(
            wire="ACECQAServiceId",
            scalar=Scalar.NORMALIZED_STRING,
            nillable=True,
            privacy=Privacy.LOW,
        )
    )
    acecqa_provider_id: str | None = sif_field(
        spec=FieldSpec(
            wire="ACECQAProviderId",
            scalar=Scalar.NORMALIZED_STRING,
            nillable=True,
            privacy=Privacy.LOW,
        )
    )
    early_childhood_provider_name: str | None = sif_field(
        spec=FieldSpec(
            wire="EarlyChildhoodProviderName",
            scalar=Scalar.NORMALIZED_STRING,
            nillable=True,
            privacy=Privacy.LOW,
        )
    )
    other_id_list: list[OtherId] | None = sif_field(
        spec=FieldSpec(
            wire="OtherIdList",
            model=OtherId,
            item="OtherId",
            items_required=True,
            nillable=True,
            privacy=Privacy.LOW,
        )
    )
    school_name: str | None = sif_field(
        spec=FieldSpec(
            wire="SchoolName", scalar=Scalar.NORMALIZED_STRING, required=True, privacy=Privacy.LOW
        )
    )
    lea_info_ref_id: str | None = sif_field(
        spec=FieldSpec(
            wire="LEAInfoRefId",
            scalar=Scalar.TOKEN,
            pattern="[a-fA-F0-9]{8}-[a-fA-F0-9]{4}-[a-fA-F0-9]{4}-[a-fA-F0-9]{4}-[a-fA-F0-9]{12}",
            nillable=True,
            privacy=Privacy.LOW,
        )
    )
    other_lea: OtherLEA | None = sif_field(
        spec=FieldSpec(wire="OtherLEA", model=OtherLEA, nillable=True, privacy=Privacy.LOW)
    )
    school_district: str | None = sif_field(
        spec=FieldSpec(
            wire="SchoolDistrict",
            scalar=Scalar.NORMALIZED_STRING,
            nillable=True,
            privacy=Privacy.LOW,
        )
    )
    school_district_local_id: str | None = sif_field(
        spec=FieldSpec(
            wire="SchoolDistrictLocalId",
            scalar=Scalar.NORMALIZED_STRING,
            nillable=True,
            privacy=Privacy.LOW,
        )
    )
    school_type: codes.SchoolLevel | str | None = sif_field(
        spec=FieldSpec(
            wire="SchoolType",
            scalar=Scalar.TOKEN,
            code=codes.SchoolLevel,
            nillable=True,
            privacy=Privacy.LOW,
        )
    )
    school_focus_list: list[codes.SchoolFocusCode | str] | None = sif_field(
        spec=FieldSpec(
            wire="SchoolFocusList",
            scalar=Scalar.TOKEN,
            code=codes.SchoolFocusCode,
            item="SchoolFocus",
            items_required=True,
            nillable=True,
            privacy=Privacy.LOW,
        )
    )
    early_childhood_provider_type: codes.EarlyChildhoodProviderType | str | None = sif_field(
        spec=FieldSpec(
            wire="EarlyChildhoodProviderType",
            scalar=Scalar.TOKEN,
            code=codes.EarlyChildhoodProviderType,
            nillable=True,
            privacy=Privacy.LOW,
        )
    )
    school_url: str | None = sif_field(
        spec=FieldSpec(wire="SchoolURL", scalar=Scalar.TOKEN, nillable=True, privacy=Privacy.LOW)
    )
    school_email_list: list[Email] | None = sif_field(
        spec=FieldSpec(
            wire="SchoolEmailList",
            model=Email,
            item="Email",
            items_required=True,
            nillable=True,
            privacy=Privacy.LOW,
        )
    )
    principal_info: PrincipalInfo | None = sif_field(
        spec=FieldSpec(
            wire="PrincipalInfo", model=PrincipalInfo, nillable=True, privacy=Privacy.LOW
        )
    )
    school_contact_list: list[SchoolContact] | None = sif_field(
        spec=FieldSpec(
            wire="SchoolContactList",
            model=SchoolContact,
            item="SchoolContact",
            items_required=True,
            nillable=True,
            privacy=Privacy.LOW,
        )
    )
    address_list: list[Address] | None = sif_field(
        spec=FieldSpec(
            wire="AddressList",
            model=Address,
            item="Address",
            items_required=True,
            nillable=True,
            privacy=Privacy.LOW,
        )
    )
    phone_number_list: list[PhoneNumber] | None = sif_field(
        spec=FieldSpec(
            wire="PhoneNumberList",
            model=PhoneNumber,
            item="PhoneNumber",
            items_required=True,
            nillable=True,
            privacy=Privacy.LOW,
        )
    )
    session_type: codes.SessionType | str | None = sif_field(
        spec=FieldSpec(
            wire="SessionType",
            scalar=Scalar.TOKEN,
            code=codes.SessionType,
            nillable=True,
            privacy=Privacy.LOW,
        )
    )
    year_levels: list[YearLevel] | None = sif_field(
        spec=FieldSpec(
            wire="YearLevels",
            model=YearLevel,
            item="YearLevel",
            items_required=True,
            nillable=True,
            privacy=Privacy.LOW,
        )
    )
    aria: Decimal | None = sif_field(
        spec=FieldSpec(wire="ARIA", scalar=Scalar.DECIMAL, nillable=True, privacy=Privacy.LOW)
    )
    operational_status: codes.OperationalStatus | str | None = sif_field(
        spec=FieldSpec(
            wire="OperationalStatus",
            scalar=Scalar.TOKEN,
            code=codes.OperationalStatus,
            nillable=True,
            privacy=Privacy.LOW,
        )
    )
    federal_electorate: codes.FederalElectorate | str | None = sif_field(
        spec=FieldSpec(
            wire="FederalElectorate",
            scalar=Scalar.TOKEN,
            code=codes.FederalElectorate,
            nillable=True,
            privacy=Privacy.LOW,
        )
    )
    campus: CampusContainer | None = sif_field(
        spec=FieldSpec(wire="Campus", model=CampusContainer, nillable=True, privacy=Privacy.LOW)
    )
    school_sector: codes.SchoolSectorCode | str | None = sif_field(
        spec=FieldSpec(
            wire="SchoolSector",
            scalar=Scalar.TOKEN,
            code=codes.SchoolSectorCode,
            required=True,
            privacy=Privacy.LOW,
        )
    )
    independent_school: codes.YesOrNoCategory | str | None = sif_field(
        spec=FieldSpec(
            wire="IndependentSchool",
            scalar=Scalar.TOKEN,
            code=codes.YesOrNoCategory,
            nillable=True,
            privacy=Privacy.LOW,
        )
    )
    non_gov_systemic_status: codes.SystemicStatus | str | None = sif_field(
        spec=FieldSpec(
            wire="NonGovSystemicStatus",
            scalar=Scalar.TOKEN,
            code=codes.SystemicStatus,
            nillable=True,
            privacy=Privacy.LOW,
        )
    )
    system: codes.SchoolSystem | str | None = sif_field(
        spec=FieldSpec(
            wire="System",
            scalar=Scalar.TOKEN,
            code=codes.SchoolSystem,
            nillable=True,
            privacy=Privacy.LOW,
        )
    )
    religious_affiliation: (
        codes.AustralianStandardClassificationOfReligiousGroupsASCRG | str | None
    ) = sif_field(
        spec=FieldSpec(
            wire="ReligiousAffiliation",
            scalar=Scalar.TOKEN,
            code=codes.AustralianStandardClassificationOfReligiousGroupsASCRG,
            nillable=True,
            privacy=Privacy.LOW,
        )
    )
    school_geographic_location: codes.SchoolLocation | str | None = sif_field(
        spec=FieldSpec(
            wire="SchoolGeographicLocation",
            scalar=Scalar.TOKEN,
            code=codes.SchoolLocation,
            nillable=True,
            privacy=Privacy.LOW,
        )
    )
    local_government_area: str | None = sif_field(
        spec=FieldSpec(
            wire="LocalGovernmentArea",
            scalar=Scalar.NORMALIZED_STRING,
            nillable=True,
            privacy=Privacy.LOW,
        )
    )
    jurisdiction_lower_house: str | None = sif_field(
        spec=FieldSpec(
            wire="JurisdictionLowerHouse",
            scalar=Scalar.NORMALIZED_STRING,
            nillable=True,
            privacy=Privacy.LOW,
        )
    )
    sla: str | None = sif_field(
        spec=FieldSpec(wire="SLA", scalar=Scalar.TOKEN, nillable=True, privacy=Privacy.LOW)
    )
    school_co_ed_status: codes.SchoolCoEdStatus | str | None = sif_field(
        spec=FieldSpec(
            wire="SchoolCoEdStatus",
            scalar=Scalar.TOKEN,
            code=codes.SchoolCoEdStatus,
            nillable=True,
            privacy=Privacy.LOW,
        )
    )
    boarding_school_status: codes.YesOrNoCategory | str | None = sif_field(
        spec=FieldSpec(
            wire="BoardingSchoolStatus",
            scalar=Scalar.TOKEN,
            code=codes.YesOrNoCategory,
            nillable=True,
            privacy=Privacy.LOW,
        )
    )
    year_level_enrollment_list: list[YearLevelEnrollment] | None = sif_field(
        spec=FieldSpec(
            wire="YearLevelEnrollmentList",
            model=YearLevelEnrollment,
            item="YearLevelEnrollment",
            items_required=True,
            nillable=True,
            privacy=Privacy.LOW,
        )
    )
    total_enrollments: TotalEnrollments | None = sif_field(
        spec=FieldSpec(
            wire="TotalEnrollments", model=TotalEnrollments, nillable=True, privacy=Privacy.LOW
        )
    )
    entity_open: dt.date | None = sif_field(
        spec=FieldSpec(wire="Entity_Open", scalar=Scalar.DATE, nillable=True, privacy=Privacy.LOW)
    )
    entity_close: dt.date | None = sif_field(
        spec=FieldSpec(wire="Entity_Close", scalar=Scalar.DATE, nillable=True, privacy=Privacy.LOW)
    )
    school_group_list: list[str] | None = sif_field(
        spec=FieldSpec(
            wire="SchoolGroupList",
            scalar=Scalar.NORMALIZED_STRING,
            item="SchoolGroup",
            items_required=True,
            nillable=True,
            privacy=Privacy.LOW,
        )
    )
    school_time_zone: codes.AustralianTimeZone | str | None = sif_field(
        spec=FieldSpec(
            wire="SchoolTimeZone",
            scalar=Scalar.TOKEN,
            code=codes.AustralianTimeZone,
            nillable=True,
            privacy=Privacy.LOW,
        )
    )
    local_code_list: list[LocalCode] | None = sif_field(
        spec=FieldSpec(
            wire="LocalCodeList",
            model=LocalCode,
            item="LocalCode",
            items_required=True,
            nillable=True,
            privacy=Privacy.LOW,
        )
    )
    sif_metadata: SifMetadata | None = sif_field(
        spec=FieldSpec(wire="SIF_Metadata", model=SifMetadata, nillable=True, privacy=Privacy.LOW)
    )
    sif_extended_elements: list[SifExtendedElement] | None = sif_field(
        spec=FieldSpec(
            wire="SIF_ExtendedElements",
            model=SifExtendedElement,
            item="SIF_ExtendedElement",
            nillable=True,
            privacy=Privacy.LOW,
        )
    )
