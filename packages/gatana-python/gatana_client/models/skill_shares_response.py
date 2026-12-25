from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define

if TYPE_CHECKING:
    from ..models.schema_1493 import Schema1493
    from ..models.schema_1496 import Schema1496
    from ..models.schema_1498 import Schema1498
    from ..models.schema_1500 import Schema1500


T = TypeVar("T", bound="SkillSharesResponse")


@_attrs_define
class SkillSharesResponse:
    """
    Attributes:
        users (list[Schema1493]): User accounts with access, oldest share first
        teams (list[Schema1496]): Teams with access, oldest share first; every member of a team has it
        servers (list[Schema1498]): Servers in order of attachment, oldest first. Server access grants read access to
            the skill
        inherited (None | Schema1500): The collection's shares, which apply to this skill as well; null at root
    """

    users: list[Schema1493]
    teams: list[Schema1496]
    servers: list[Schema1498]
    inherited: None | Schema1500

    def to_dict(self) -> dict[str, Any]:
        from ..models.schema_1500 import Schema1500

        users = []
        for componentsschemas_schema1492_item_data in self.users:
            componentsschemas_schema1492_item = componentsschemas_schema1492_item_data.to_dict()
            users.append(componentsschemas_schema1492_item)

        teams = []
        for componentsschemas_schema1495_item_data in self.teams:
            componentsschemas_schema1495_item = componentsschemas_schema1495_item_data.to_dict()
            teams.append(componentsschemas_schema1495_item)

        servers = []
        for componentsschemas_schema1497_item_data in self.servers:
            componentsschemas_schema1497_item = componentsschemas_schema1497_item_data.to_dict()
            servers.append(componentsschemas_schema1497_item)

        inherited: dict[str, Any] | None
        if isinstance(self.inherited, Schema1500):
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
        from ..models.schema_1493 import Schema1493
        from ..models.schema_1496 import Schema1496
        from ..models.schema_1498 import Schema1498
        from ..models.schema_1500 import Schema1500

        d = dict(src_dict)
        users = []
        _users = d.pop("users")
        for componentsschemas_schema1492_item_data in _users:
            componentsschemas_schema1492_item = Schema1493.from_dict(componentsschemas_schema1492_item_data)

            users.append(componentsschemas_schema1492_item)

        teams = []
        _teams = d.pop("teams")
        for componentsschemas_schema1495_item_data in _teams:
            componentsschemas_schema1495_item = Schema1496.from_dict(componentsschemas_schema1495_item_data)

            teams.append(componentsschemas_schema1495_item)

        servers = []
        _servers = d.pop("servers")
        for componentsschemas_schema1497_item_data in _servers:
            componentsschemas_schema1497_item = Schema1498.from_dict(componentsschemas_schema1497_item_data)

            servers.append(componentsschemas_schema1497_item)

        def _parse_inherited(data: object) -> None | Schema1500:
            if data is None:
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                componentsschemas_schema1499_type_0 = Schema1500.from_dict(data)

                return componentsschemas_schema1499_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | Schema1500, data)

        inherited = _parse_inherited(d.pop("inherited"))

        skill_shares_response = cls(
            users=users,
            teams=teams,
            servers=servers,
            inherited=inherited,
        )

        return skill_shares_response
