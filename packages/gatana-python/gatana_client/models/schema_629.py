from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define

from ..models.schema_630 import Schema630

T = TypeVar("T", bound="Schema629")


@_attrs_define
class Schema629:
    """
    Attributes:
        exchange_type (Schema630):
        audience (str):
        resource (str):
    """

    exchange_type: Schema630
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
        exchange_type = Schema630(d.pop("exchangeType"))

        audience = d.pop("audience")

        resource = d.pop("resource")

        schema_629 = cls(
            exchange_type=exchange_type,
            audience=audience,
            resource=resource,
        )

        return schema_629
