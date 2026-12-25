from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define

if TYPE_CHECKING:
    from ..models.schema_875_item import Schema875Item
    from ..models.schema_876_item import Schema876Item


T = TypeVar("T", bound="GetMembersResponse")


@_attrs_define
class GetMembersResponse:
    """
    Attributes:
        teams (list[Schema875Item]):
        users (list[Schema876Item]):
    """

    teams: list[Schema875Item]
    users: list[Schema876Item]

    def to_dict(self) -> dict[str, Any]:
        teams = []
        for componentsschemas_schema875_item_data in self.teams:
            componentsschemas_schema875_item = componentsschemas_schema875_item_data.to_dict()
            teams.append(componentsschemas_schema875_item)

        users = []
        for componentsschemas_schema876_item_data in self.users:
            componentsschemas_schema876_item = componentsschemas_schema876_item_data.to_dict()
            users.append(componentsschemas_schema876_item)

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
        from ..models.schema_875_item import Schema875Item
        from ..models.schema_876_item import Schema876Item

        d = dict(src_dict)
        teams = []
        _teams = d.pop("teams")
        for componentsschemas_schema875_item_data in _teams:
            componentsschemas_schema875_item = Schema875Item.from_dict(componentsschemas_schema875_item_data)

            teams.append(componentsschemas_schema875_item)

        users = []
        _users = d.pop("users")
        for componentsschemas_schema876_item_data in _users:
            componentsschemas_schema876_item = Schema876Item.from_dict(componentsschemas_schema876_item_data)

            users.append(componentsschemas_schema876_item)

        get_members_response = cls(
            teams=teams,
            users=users,
        )

        return get_members_response
