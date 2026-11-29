from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, Literal, TypeVar, cast

from attrs import define as _attrs_define

if TYPE_CHECKING:
    from ..models.server_dto import ServerDto


T = TypeVar("T", bound="ListMcpServersResponse200Type0")


@_attrs_define
class ListMcpServersResponse200Type0:
    """
    Attributes:
        format_ (Literal['full']):
        servers (list[ServerDto]):
    """

    format_: Literal["full"]
    servers: list[ServerDto]

    def to_dict(self) -> dict[str, Any]:
        format_ = self.format_

        servers = []
        for servers_item_data in self.servers:
            servers_item = servers_item_data.to_dict()
            servers.append(servers_item)

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "format": format_,
                "servers": servers,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.server_dto import ServerDto

        d = dict(src_dict)
        format_ = cast(Literal["full"], d.pop("format"))
        if format_ != "full":
            raise ValueError(f"format must match const 'full', got '{format_}'")

        servers = []
        _servers = d.pop("servers")
        for servers_item_data in _servers:
            servers_item = ServerDto.from_dict(servers_item_data)

            servers.append(servers_item)

        list_mcp_servers_response_200_type_0 = cls(
            format_=format_,
            servers=servers,
        )

        return list_mcp_servers_response_200_type_0
