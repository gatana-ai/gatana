from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

if TYPE_CHECKING:
    from ..models.schema_798 import Schema798


T = TypeVar("T", bound="Schema796")


@_attrs_define
class Schema796:
    """The value and source of each option"""

    additional_properties: dict[str, Schema798] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:

        field_dict: dict[str, Any] = {}
        for prop_name, prop in self.additional_properties.items():
            field_dict[prop_name] = prop.to_dict()

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.schema_798 import Schema798

        d = dict(src_dict)
        schema_796 = cls()

        additional_properties = {}
        for prop_name, prop_dict in d.items():
            additional_property = Schema798.from_dict(prop_dict)

            additional_properties[prop_name] = additional_property

        schema_796.additional_properties = additional_properties
        return schema_796

    @property
    def additional_keys(self) -> list[str]:
        return list(self.additional_properties.keys())

    def __getitem__(self, key: str) -> Schema798:
        return self.additional_properties[key]

    def __setitem__(self, key: str, value: Schema798) -> None:
        self.additional_properties[key] = value

    def __delitem__(self, key: str) -> None:
        del self.additional_properties[key]

    def __contains__(self, key: str) -> bool:
        return key in self.additional_properties
