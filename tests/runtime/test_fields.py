"""Declaration of model fields."""

from __future__ import annotations

import dataclasses

import pytest

from pysifau._runtime.fields import FieldSpec, sif_field, specs_of
from pysifau._runtime.model import SifModel
from pysifau._runtime.scalars import Scalar
from pysifau._runtime.values import scalar_of


class Test_SifField:
    """The ``sif_field`` function."""

    def test_a_field_is_optional_and_keeps_its_description(self) -> None:
        spec: FieldSpec = FieldSpec(wire="LocalId", scalar=Scalar.TOKEN)
        model: type = dataclasses.make_dataclass(
            cls_name="Thing",
            fields=[("local_id", "str | None", sif_field(spec=spec))],
            bases=(SifModel,),
            kw_only=True,
        )

        assert model().local_id is None
        assert [(item.name, item.wire) for item in specs_of(model=model)] == [
            ("local_id", "LocalId")
        ]

    def test_a_broken_declaration_names_the_field(self) -> None:
        spec: FieldSpec = FieldSpec(wire="LocalId", name="local_id")

        with pytest.raises(expected_exception=TypeError, match="local_id"):
            scalar_of(spec=spec)
