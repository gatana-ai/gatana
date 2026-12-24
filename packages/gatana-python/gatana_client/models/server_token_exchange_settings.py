from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.schema_65 import Schema65
from ..types import UNSET, Unset

T = TypeVar("T", bound="ServerTokenExchangeSettings")


@_attrs_define
class ServerTokenExchangeSettings:
    """
    Attributes:
        exchange_type (Schema65 | Unset):
        audience (str | Unset):
        resource (str | Unset):
    """

    exchange_type: Schema65 | Unset = UNSET
    audience: str | Unset = UNSET
    resource: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        exchange_type: str | Unset = UNSET
        if not isinstance(self.exchange_type, Unset):
            exchange_type = self.exchange_type.value

        audience = self.audience

        resource = self.resource

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if exchange_type is not UNSET:
            field_dict["exchangeType"] = exchange_type
        if audience is not UNSET:
            field_dict["audience"] = audience
        if resource is not UNSET:
            field_dict["resource"] = resource

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        _exchange_type = d.pop("exchangeType", UNSET)
        exchange_type: Schema65 | Unset
        if isinstance(_exchange_type, Unset):
            exchange_type = UNSET
        else:
            exchange_type = Schema65(_exchange_type)

        audience = d.pop("audience", UNSET)

        resource = d.pop("resource", UNSET)

        server_token_exchange_settings = cls(
            exchange_type=exchange_type,
            audience=audience,
            resource=resource,
        )

        server_token_exchange_settings.additional_properties = d
        return server_token_exchange_settings

    @property
    def additional_keys(self) -> list[str]:
        return list(self.additional_properties.keys())

    def __getitem__(self, key: str) -> Any:
        return self.additional_properties[key]

    def __setitem__(self, key: str, value: Any) -> None:
        self.additional_properties[key] = value

    def __delitem__(self, key: str) -> None:
        del self.additional_properties[key]

    def __contains__(self, key: str) -> bool:
        return key in self.additional_properties
