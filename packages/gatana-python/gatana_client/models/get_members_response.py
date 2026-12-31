from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define

if TYPE_CHECKING:
    from ..models.schema_881_item import Schema881Item
    from ..models.schema_882_item import Schema882Item


T = TypeVar("T", bound="GetMembersResponse")


@_attrs_define
class GetMembersResponse:
    """
    Attributes:
        teams (list[Schema881Item]):
        users (list[Schema882Item]):
    """

    teams: list[Schema881Item]
    users: list[Schema882Item]

    def to_dict(self) -> dict[str, Any]:
        teams = []
        for componentsschemas_schema881_item_data in self.teams:
            componentsschemas_schema881_item = componentsschemas_schema881_item_data.to_dict()
            teams.append(componentsschemas_schema881_item)

        users = []
        for componentsschemas_schema882_item_data in self.users:
            componentsschemas_schema882_item = componentsschemas_schema882_item_data.to_dict()
            users.append(componentsschemas_schema882_item)

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "teams": teams,
                "users": users,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.schema_881_item import Schema881Item
        from ..models.schema_882_item import Schema882Item

        d = dict(src_dict)
        teams = []
        _teams = d.pop("teams")
        for componentsschemas_schema881_item_data in _teams:
            componentsschemas_schema881_item = Schema881Item.from_dict(componentsschemas_schema881_item_data)

            teams.append(componentsschemas_schema881_item)

        users = []
        _users = d.pop("users")
        for componentsschemas_schema882_item_data in _users:
            componentsschemas_schema882_item = Schema882Item.from_dict(componentsschemas_schema882_item_data)

            users.append(componentsschemas_schema882_item)

        get_members_response = cls(
            teams=teams,
            users=users,
        )

        return get_members_response
