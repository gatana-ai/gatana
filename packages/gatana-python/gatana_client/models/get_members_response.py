from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define

if TYPE_CHECKING:
    from ..models.schema_858_item import Schema858Item
    from ..models.schema_859_item import Schema859Item


T = TypeVar("T", bound="GetMembersResponse")


@_attrs_define
class GetMembersResponse:
    """
    Attributes:
        teams (list[Schema858Item]):
        users (list[Schema859Item]):
    """

    teams: list[Schema858Item]
    users: list[Schema859Item]

    def to_dict(self) -> dict[str, Any]:
        teams = []
        for componentsschemas_schema858_item_data in self.teams:
            componentsschemas_schema858_item = componentsschemas_schema858_item_data.to_dict()
            teams.append(componentsschemas_schema858_item)

        users = []
        for componentsschemas_schema859_item_data in self.users:
            componentsschemas_schema859_item = componentsschemas_schema859_item_data.to_dict()
            users.append(componentsschemas_schema859_item)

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
        from ..models.schema_858_item import Schema858Item
        from ..models.schema_859_item import Schema859Item

        d = dict(src_dict)
        teams = []
        _teams = d.pop("teams")
        for componentsschemas_schema858_item_data in _teams:
            componentsschemas_schema858_item = Schema858Item.from_dict(componentsschemas_schema858_item_data)

            teams.append(componentsschemas_schema858_item)

        users = []
        _users = d.pop("users")
        for componentsschemas_schema859_item_data in _users:
            componentsschemas_schema859_item = Schema859Item.from_dict(componentsschemas_schema859_item_data)

            users.append(componentsschemas_schema859_item)

        get_members_response = cls(
            teams=teams,
            users=users,
        )

        return get_members_response
