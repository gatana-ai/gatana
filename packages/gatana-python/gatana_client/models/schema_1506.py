from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define

from ..models.schema_1432 import Schema1432

if TYPE_CHECKING:
    from ..models.schema_1499 import Schema1499
    from ..models.schema_1502 import Schema1502


T = TypeVar("T", bound="Schema1506")


@_attrs_define
class Schema1506:
    """
    Attributes:
        collection_id (str):
        collection_name (str):
        visibility (Schema1432):
        users (list[Schema1499]): User accounts with access, oldest share first
        teams (list[Schema1502]): Teams with access, oldest share first; every member of a team has it
    """

    collection_id: str
    collection_name: str
    visibility: Schema1432
    users: list[Schema1499]
    teams: list[Schema1502]

    def to_dict(self) -> dict[str, Any]:
        collection_id = self.collection_id

        collection_name = self.collection_name

        visibility = self.visibility.value

        users = []
        for componentsschemas_schema1498_item_data in self.users:
            componentsschemas_schema1498_item = componentsschemas_schema1498_item_data.to_dict()
            users.append(componentsschemas_schema1498_item)

        teams = []
        for componentsschemas_schema1501_item_data in self.teams:
            componentsschemas_schema1501_item = componentsschemas_schema1501_item_data.to_dict()
            teams.append(componentsschemas_schema1501_item)

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "collectionId": collection_id,
                "collectionName": collection_name,
                "visibility": visibility,
                "users": users,
                "teams": teams,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.schema_1499 import Schema1499
        from ..models.schema_1502 import Schema1502

        d = dict(src_dict)
        collection_id = d.pop("collectionId")

        collection_name = d.pop("collectionName")

        visibility = Schema1432(d.pop("visibility"))

        users = []
        _users = d.pop("users")
        for componentsschemas_schema1498_item_data in _users:
            componentsschemas_schema1498_item = Schema1499.from_dict(componentsschemas_schema1498_item_data)

            users.append(componentsschemas_schema1498_item)

        teams = []
        _teams = d.pop("teams")
        for componentsschemas_schema1501_item_data in _teams:
            componentsschemas_schema1501_item = Schema1502.from_dict(componentsschemas_schema1501_item_data)

            teams.append(componentsschemas_schema1501_item)

        schema_1506 = cls(
            collection_id=collection_id,
            collection_name=collection_name,
            visibility=visibility,
            users=users,
            teams=teams,
        )

        return schema_1506
