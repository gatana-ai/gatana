from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define

from ..models.schema_626 import Schema626

T = TypeVar("T", bound="ServerTokenExchangeSettingsOutput")


@_attrs_define
class ServerTokenExchangeSettingsOutput:
    """
    Attributes:
        exchange_type (Schema626):
        audience (str):
        resource (str):
    """

    exchange_type: Schema626
    audience: str
    resource: str

    def to_dict(self) -> dict[str, Any]:
        exchange_type = self.exchange_type.value

        audience = self.audience

        resource = self.resource

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "exchangeType": exchange_type,
                "audience": audience,
                "resource": resource,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        exchange_type = Schema626(d.pop("exchangeType"))

        audience = d.pop("audience")

        resource = d.pop("resource")

        server_token_exchange_settings_output = cls(
            exchange_type=exchange_type,
            audience=audience,
            resource=resource,
        )

        return server_token_exchange_settings_output
