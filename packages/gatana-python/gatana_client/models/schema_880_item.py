from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define

from ..models.schema_500 import Schema500

T = TypeVar("T", bound="Schema880Item")


@_attrs_define
class Schema880Item:
    """
    Attributes:
        role (Schema500):
        id (str):
        name (str):
        email (str):
    """

    role: Schema500
    id: str
    name: str
    email: str

    def to_dict(self) -> dict[str, Any]:
        role = self.role.value

        id = self.id

        name = self.name

        email = self.email

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "role": role,
                "id": id,
                "name": name,
                "email": email,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        role = Schema500(d.pop("role"))

        id = d.pop("id")

        name = d.pop("name")

        email = d.pop("email")

        schema_880_item = cls(
            role=role,
            id=id,
            name=name,
            email=email,
        )

        return schema_880_item
