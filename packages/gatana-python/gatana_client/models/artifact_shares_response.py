from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define

if TYPE_CHECKING:
    from ..models.schema_1388 import Schema1388
    from ..models.schema_1390 import Schema1390


T = TypeVar("T", bound="ArtifactSharesResponse")


@_attrs_define
class ArtifactSharesResponse:
    """
    Attributes:
        users (list[Schema1388]): User accounts the artifact is shared with, oldest share first
        teams (list[Schema1390]): Teams the artifact is shared with, oldest share first; every member of a team can open
            it
    """

    users: list[Schema1388]
    teams: list[Schema1390]

    def to_dict(self) -> dict[str, Any]:
        users = []
        for componentsschemas_schema1387_item_data in self.users:
            componentsschemas_schema1387_item = componentsschemas_schema1387_item_data.to_dict()
            users.append(componentsschemas_schema1387_item)

        teams = []
        for componentsschemas_schema1389_item_data in self.teams:
            componentsschemas_schema1389_item = componentsschemas_schema1389_item_data.to_dict()
            teams.append(componentsschemas_schema1389_item)

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "users": users,
                "teams": teams,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.schema_1388 import Schema1388
        from ..models.schema_1390 import Schema1390

        d = dict(src_dict)
        users = []
        _users = d.pop("users")
        for componentsschemas_schema1387_item_data in _users:
            componentsschemas_schema1387_item = Schema1388.from_dict(componentsschemas_schema1387_item_data)

            users.append(componentsschemas_schema1387_item)

        teams = []
        _teams = d.pop("teams")
        for componentsschemas_schema1389_item_data in _teams:
            componentsschemas_schema1389_item = Schema1390.from_dict(componentsschemas_schema1389_item_data)

            teams.append(componentsschemas_schema1389_item)

        artifact_shares_response = cls(
            users=users,
            teams=teams,
        )

        return artifact_shares_response
