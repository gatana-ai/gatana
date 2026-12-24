from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define

if TYPE_CHECKING:
    from ..models.schema_1490 import Schema1490
    from ..models.schema_1493 import Schema1493
    from ..models.schema_1495 import Schema1495
    from ..models.schema_1497 import Schema1497


T = TypeVar("T", bound="SkillSharesResponse")


@_attrs_define
class SkillSharesResponse:
    """
    Attributes:
        users (list[Schema1490]): User accounts with access, oldest share first
        teams (list[Schema1493]): Teams with access, oldest share first; every member of a team has it
        servers (list[Schema1495]): Servers in order of attachment, oldest first. Server access grants read access to
            the skill
        inherited (None | Schema1497): The collection's shares, which apply to this skill as well; null at root
    """

    users: list[Schema1490]
    teams: list[Schema1493]
    servers: list[Schema1495]
    inherited: None | Schema1497

    def to_dict(self) -> dict[str, Any]:
        from ..models.schema_1497 import Schema1497

        users = []
        for componentsschemas_schema1489_item_data in self.users:
            componentsschemas_schema1489_item = componentsschemas_schema1489_item_data.to_dict()
            users.append(componentsschemas_schema1489_item)

        teams = []
        for componentsschemas_schema1492_item_data in self.teams:
            componentsschemas_schema1492_item = componentsschemas_schema1492_item_data.to_dict()
            teams.append(componentsschemas_schema1492_item)

        servers = []
        for componentsschemas_schema1494_item_data in self.servers:
            componentsschemas_schema1494_item = componentsschemas_schema1494_item_data.to_dict()
            servers.append(componentsschemas_schema1494_item)

        inherited: dict[str, Any] | None
        if isinstance(self.inherited, Schema1497):
            inherited = self.inherited.to_dict()
        else:
            inherited = self.inherited

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "users": users,
                "teams": teams,
                "servers": servers,
                "inherited": inherited,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.schema_1490 import Schema1490
        from ..models.schema_1493 import Schema1493
        from ..models.schema_1495 import Schema1495
        from ..models.schema_1497 import Schema1497

        d = dict(src_dict)
        users = []
        _users = d.pop("users")
        for componentsschemas_schema1489_item_data in _users:
            componentsschemas_schema1489_item = Schema1490.from_dict(componentsschemas_schema1489_item_data)

            users.append(componentsschemas_schema1489_item)

        teams = []
        _teams = d.pop("teams")
        for componentsschemas_schema1492_item_data in _teams:
            componentsschemas_schema1492_item = Schema1493.from_dict(componentsschemas_schema1492_item_data)

            teams.append(componentsschemas_schema1492_item)

        servers = []
        _servers = d.pop("servers")
        for componentsschemas_schema1494_item_data in _servers:
            componentsschemas_schema1494_item = Schema1495.from_dict(componentsschemas_schema1494_item_data)

            servers.append(componentsschemas_schema1494_item)

        def _parse_inherited(data: object) -> None | Schema1497:
            if data is None:
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                componentsschemas_schema1496_type_0 = Schema1497.from_dict(data)

                return componentsschemas_schema1496_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | Schema1497, data)

        inherited = _parse_inherited(d.pop("inherited"))

        skill_shares_response = cls(
            users=users,
            teams=teams,
            servers=servers,
            inherited=inherited,
        )

        return skill_shares_response
