from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define

if TYPE_CHECKING:
    from ..models.schema_520_enabled_servers import Schema520EnabledServers


T = TypeVar("T", bound="Schema520")


@_attrs_define
class Schema520:
    """
    Attributes:
        enabled_servers (Schema520EnabledServers):
    """

    enabled_servers: Schema520EnabledServers

    def to_dict(self) -> dict[str, Any]:
        enabled_servers = self.enabled_servers.to_dict()

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "enabledServers": enabled_servers,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.schema_520_enabled_servers import Schema520EnabledServers

        d = dict(src_dict)
        enabled_servers = Schema520EnabledServers.from_dict(d.pop("enabledServers"))

        schema_520 = cls(
            enabled_servers=enabled_servers,
        )

        return schema_520
