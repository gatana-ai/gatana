from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define

if TYPE_CHECKING:
    from ..models.schema_879_item import Schema879Item
    from ..models.schema_880_item import Schema880Item


T = TypeVar("T", bound="GetMembersResponse")


@_attrs_define
class GetMembersResponse:
    """
    Attributes:
        teams (list[Schema879Item]):
        users (list[Schema880Item]):
    """

    teams: list[Schema879Item]
    users: list[Schema880Item]

    def to_dict(self) -> dict[str, Any]:
        teams = []
        for componentsschemas_schema879_item_data in self.teams:
            componentsschemas_schema879_item = componentsschemas_schema879_item_data.to_dict()
            teams.append(componentsschemas_schema879_item)

        users = []
        for componentsschemas_schema880_item_data in self.users:
            componentsschemas_schema880_item = componentsschemas_schema880_item_data.to_dict()
            users.append(componentsschemas_schema880_item)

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
        from ..models.schema_879_item import Schema879Item
        from ..models.schema_880_item import Schema880Item

        d = dict(src_dict)
        teams = []
        _teams = d.pop("teams")
        for componentsschemas_schema879_item_data in _teams:
            componentsschemas_schema879_item = Schema879Item.from_dict(componentsschemas_schema879_item_data)

            teams.append(componentsschemas_schema879_item)

        users = []
        _users = d.pop("users")
        for componentsschemas_schema880_item_data in _users:
            componentsschemas_schema880_item = Schema880Item.from_dict(componentsschemas_schema880_item_data)

            users.append(componentsschemas_schema880_item)

        get_members_response = cls(
            teams=teams,
            users=users,
        )

        return get_members_response
