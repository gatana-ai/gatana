from __future__ import annotations

from collections.abc import Mapping
from typing import Any, Literal, TypeVar, cast

from attrs import define as _attrs_define

T = TypeVar("T", bound="Schema1552")


@_attrs_define
class Schema1552:
    """DNS record for domain verification

    Attributes:
        type_ (Literal['TXT']): Type of the DNS record
        name (str): Full name of the DNS record
        value (str): Value of the DNS record. Each organization has its own value
    """

    type_: Literal["TXT"]
    name: str
    value: str

    def to_dict(self) -> dict[str, Any]:
        type_ = self.type_

        name = self.name

        value = self.value

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "type": type_,
                "name": name,
                "value": value,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        type_ = cast(Literal["TXT"], d.pop("type"))
        if type_ != "TXT":
            raise ValueError(f"type must match const 'TXT', got '{type_}'")

        name = d.pop("name")

        value = d.pop("value")

        schema_1552 = cls(
            type_=type_,
            name=name,
            value=value,
        )

        return schema_1552
