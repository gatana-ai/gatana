from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define

from ..models.schema_497 import Schema497

T = TypeVar("T", bound="Schema875Item")


@_attrs_define
class Schema875Item:
    """
    Attributes:
        role (Schema497):
        id (str):
        name (str):
    """

    role: Schema497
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
        role = Schema497(d.pop("role"))

        id = d.pop("id")

        name = d.pop("name")

        schema_875_item = cls(
            role=role,
            id=id,
            name=name,
        )

        return schema_875_item
