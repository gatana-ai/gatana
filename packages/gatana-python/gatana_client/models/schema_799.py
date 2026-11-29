from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define

from ..models.transport_config_type import TransportConfigType
from ..types import UNSET, Unset

T = TypeVar("T", bound="Schema799")


@_attrs_define
class Schema799:
    """Transport type and, when available, the built-in server ID.

    Attributes:
        type_ (TransportConfigType):
        id (str | Unset):
    """

    type_: TransportConfigType
    id: str | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        type_ = self.type_.value

        id = self.id

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "type": type_,
            }
        )
        if id is not UNSET:
            field_dict["id"] = id

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        type_ = TransportConfigType(d.pop("type"))

        id = d.pop("id", UNSET)

        schema_799 = cls(
            type_=type_,
            id=id,
        )

        return schema_799
