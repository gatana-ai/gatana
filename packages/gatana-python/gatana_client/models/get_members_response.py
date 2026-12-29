from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define

if TYPE_CHECKING:
    from ..models.schema_877_item import Schema877Item
    from ..models.schema_878_item import Schema878Item


T = TypeVar("T", bound="GetMembersResponse")


@_attrs_define
class GetMembersResponse:
    """
    Attributes:
        teams (list[Schema877Item]):
        users (list[Schema878Item]):
    """

    teams: list[Schema877Item]
    users: list[Schema878Item]

    def to_dict(self) -> dict[str, Any]:
        teams = []
        for componentsschemas_schema877_item_data in self.teams:
            componentsschemas_schema877_item = componentsschemas_schema877_item_data.to_dict()
            teams.append(componentsschemas_schema877_item)

        users = []
        for componentsschemas_schema878_item_data in self.users:
            componentsschemas_schema878_item = componentsschemas_schema878_item_data.to_dict()
            users.append(componentsschemas_schema878_item)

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
        from ..models.schema_877_item import Schema877Item
        from ..models.schema_878_item import Schema878Item

        d = dict(src_dict)
        teams = []
        _teams = d.pop("teams")
        for componentsschemas_schema877_item_data in _teams:
            componentsschemas_schema877_item = Schema877Item.from_dict(componentsschemas_schema877_item_data)

            teams.append(componentsschemas_schema877_item)

        users = []
        _users = d.pop("users")
        for componentsschemas_schema878_item_data in _users:
            componentsschemas_schema878_item = Schema878Item.from_dict(componentsschemas_schema878_item_data)

            users.append(componentsschemas_schema878_item)

        get_members_response = cls(
            teams=teams,
            users=users,
        )

        return get_members_response
