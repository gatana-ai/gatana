from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define

from ..models.schema_1488_item_type import Schema1488ItemType
from ..types import UNSET, Unset

T = TypeVar("T", bound="Schema1488Item")


@_attrs_define
class Schema1488Item:
    """
    Attributes:
        type_ (Schema1488ItemType): 'organization' for a skill that the organization wrote, 'server' for a skill of a
            connected MCP server, 'builtin' for a skill that comes with Gatana
        name (str):
        description (str): One line saying when to use the skill
        gateway_uri (str): URI that agents use to read SKILL.md through Gatana. For built-in skills, pass it as uri to
            getBuiltinSkillFile
        id (str | Unset):
        server_slug (str | Unset):
        uri (str | Unset):
    """

    type_: Schema1488ItemType
    name: str
    description: str
    gateway_uri: str
    id: str | Unset = UNSET
    server_slug: str | Unset = UNSET
    uri: str | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        type_ = self.type_.value

        name = self.name

        description = self.description

        gateway_uri = self.gateway_uri

        id = self.id

        server_slug = self.server_slug

        uri = self.uri

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "type": type_,
                "name": name,
                "description": description,
                "gatewayUri": gateway_uri,
            }
        )
        if id is not UNSET:
            field_dict["id"] = id
        if server_slug is not UNSET:
            field_dict["serverSlug"] = server_slug
        if uri is not UNSET:
            field_dict["uri"] = uri

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        type_ = Schema1488ItemType(d.pop("type"))

        name = d.pop("name")

        description = d.pop("description")

        gateway_uri = d.pop("gatewayUri")

        id = d.pop("id", UNSET)

        server_slug = d.pop("serverSlug", UNSET)

        uri = d.pop("uri", UNSET)

        schema_1488_item = cls(
            type_=type_,
            name=name,
            description=description,
            gateway_uri=gateway_uri,
            id=id,
            server_slug=server_slug,
            uri=uri,
        )

        return schema_1488_item
