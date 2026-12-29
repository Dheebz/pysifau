# GENERATED FILE. DO NOT EDIT. Run: uv run python -m tools.generate
# Source: SIF AU 3.6.4, SHA256SUMS hash:
# f791666f84a672c7e295aebfa069c3c2f72a4c7666a8ad0861f8e0fb91446685
"""SIF AU types: identity."""

from __future__ import annotations

from dataclasses import dataclass
from typing import ClassVar

from pysifau import codes
from pysifau._runtime.fields import FieldSpec, Kind, Privacy, sif_field
from pysifau._runtime.model import SifModel, SifObject
from pysifau._runtime.scalars import Scalar
from pysifau.models.common import (
    IdentityAssertion,
    LocalCode,
    Password,
    SifExtendedElement,
    SifMetadata,
)


@dataclass(slots=True, kw_only=True, repr=False)
class IdentitySifRefId(SifModel):
    """SIF ``IdentitySifRefId``.

    The SIF RefId of a StudentPersonal, StaffPersonal, or StudentContactPersonal object.

    Attributes:
        sif_ref_object: The type of SIF object that the SIF_RefId attribute identifies.
        value: The text of the element.
    """

    sif_ref_object: codes.IdentitySifRefIdSifRefObject | str | None = sif_field(
        spec=FieldSpec(
            wire="SIF_RefObject",
            scalar=Scalar.TOKEN,
            code=codes.IdentitySifRefIdSifRefObject,
            kind=Kind.ATTRIBUTE,
            required=True,
            privacy=Privacy.HIGH,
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
class Identity(SifObject):
    """SIF ``Identity``.

    This object allows a system that stores network identities and/or passwords to share them
    with other applications through SIF. The provider of the Identity object may only support
    providing an identity or a password, or it may support both.

    Attributes:
        ref_id: The SIF RefId that uniquely identifies this object.
        sif_ref_id: The SIF RefId of a StudentPersonal, StaffPersonal, or StudentContactPersonal
            object.
        authentication_source: The type of source system that produced this Identity object.
        identity_assertions: The list of identity assertions for this user.
        password_list: Allows a provider or publisher to specify the same password using
            multiple algorithms, if supported.
        authentication_source_global_uid: The globally unique person identifier that links
            together separate Identity objects which reference the same Person.
        local_code_list: A list of local values important to transmit with this object.
        sif_metadata: SIF ``SIF_Metadata``.
        sif_extended_elements: SIF ``SIF_ExtendedElements``.
    """

    sif_name: ClassVar[str] = "Identity"
    sif_collection: ClassVar[str] = "Identitys"
    sif_privacy: ClassVar[Privacy] = Privacy.HIGH
    ref_id: str | None = sif_field(
        spec=FieldSpec(
            wire="RefId",
            scalar=Scalar.TOKEN,
            pattern="[a-fA-F0-9]{8}-[a-fA-F0-9]{4}-[a-fA-F0-9]{4}-[a-fA-F0-9]{4}-[a-fA-F0-9]{12}",
            kind=Kind.ATTRIBUTE,
            required=True,
            privacy=Privacy.HIGH,
        )
    )
    sif_ref_id: IdentitySifRefId | None = sif_field(
        spec=FieldSpec(
            wire="SIF_RefId", model=IdentitySifRefId, required=True, privacy=Privacy.HIGH
        )
    )
    authentication_source: codes.IdentityAuthenticationSource | str | None = sif_field(
        spec=FieldSpec(
            wire="AuthenticationSource",
            scalar=Scalar.TOKEN,
            code=codes.IdentityAuthenticationSource,
            required=True,
            privacy=Privacy.HIGH,
        )
    )
    identity_assertions: list[IdentityAssertion] | None = sif_field(
        spec=FieldSpec(
            wire="IdentityAssertions",
            model=IdentityAssertion,
            item="IdentityAssertion",
            items_required=True,
            nillable=True,
            privacy=Privacy.HIGH,
        )
    )
    password_list: list[Password] | None = sif_field(
        spec=FieldSpec(
            wire="PasswordList",
            model=Password,
            item="Password",
            items_required=True,
            nillable=True,
            privacy=Privacy.HIGH,
        )
    )
    authentication_source_global_uid: str | None = sif_field(
        spec=FieldSpec(
            wire="AuthenticationSourceGlobalUID",
            scalar=Scalar.TOKEN,
            pattern="[a-fA-F0-9]{8}-[a-fA-F0-9]{4}-[a-fA-F0-9]{4}-[a-fA-F0-9]{4}-[a-fA-F0-9]{12}",
            nillable=True,
            privacy=Privacy.HIGH,
        )
    )
    local_code_list: list[LocalCode] | None = sif_field(
        spec=FieldSpec(
            wire="LocalCodeList",
            model=LocalCode,
            item="LocalCode",
            items_required=True,
            nillable=True,
            privacy=Privacy.HIGH,
        )
    )
    sif_metadata: SifMetadata | None = sif_field(
        spec=FieldSpec(wire="SIF_Metadata", model=SifMetadata, nillable=True, privacy=Privacy.HIGH)
    )
    sif_extended_elements: list[SifExtendedElement] | None = sif_field(
        spec=FieldSpec(
            wire="SIF_ExtendedElements",
            model=SifExtendedElement,
            item="SIF_ExtendedElement",
            nillable=True,
            privacy=Privacy.HIGH,
        )
    )
