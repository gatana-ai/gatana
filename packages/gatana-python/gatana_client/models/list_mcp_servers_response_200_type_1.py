from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, Literal, TypeVar, cast

from attrs import define as _attrs_define

if TYPE_CHECKING:
    from ..models.server_list_item_dto import ServerListItemDto


T = TypeVar("T", bound="ListMcpServersResponse200Type1")


@_attrs_define
class ListMcpServersResponse200Type1:
    """
    Attributes:
        format_ (Literal['light']):
        servers (list[ServerListItemDto]):
    """

    format_: Literal["light"]
    servers: list[ServerListItemDto]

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
        from ..models.server_list_item_dto import ServerListItemDto

        d = dict(src_dict)
        format_ = cast(Literal["light"], d.pop("format"))
        if format_ != "light":
            raise ValueError(f"format must match const 'light', got '{format_}'")

        servers = []
        _servers = d.pop("servers")
        for servers_item_data in _servers:
            servers_item = ServerListItemDto.from_dict(servers_item_data)

            servers.append(servers_item)

        list_mcp_servers_response_200_type_1 = cls(
            format_=format_,
            servers=servers,
        )

        return list_mcp_servers_response_200_type_1
