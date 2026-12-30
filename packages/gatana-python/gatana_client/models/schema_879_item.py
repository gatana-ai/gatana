from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define

from ..models.schema_500 import Schema500

T = TypeVar("T", bound="Schema879Item")


@_attrs_define
class Schema879Item:
    """
    Attributes:
        role (Schema500):
        id (str):
        name (str):
    """

    role: Schema500
    id: str
    name: str

    def to_dict(self) -> dict[str, Any]:
        role = self.role.value

        id = self.id

        name = self.name

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "role": role,
                "id": id,
                "name": name,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        role = Schema500(d.pop("role"))

        id = d.pop("id")

        name = d.pop("name")

        schema_879_item = cls(
            role=role,
            id=id,
            name=name,
        )

        return schema_879_item
