from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define

from ..models.schema_1430 import Schema1430

if TYPE_CHECKING:
    from ..models.schema_1493 import Schema1493
    from ..models.schema_1496 import Schema1496


T = TypeVar("T", bound="Schema1500")


@_attrs_define
class Schema1500:
    """
    Attributes:
        collection_id (str):
        collection_name (str):
        visibility (Schema1430):
        users (list[Schema1493]): User accounts with access, oldest share first
        teams (list[Schema1496]): Teams with access, oldest share first; every member of a team has it
    """

    collection_id: str
    collection_name: str
    visibility: Schema1430
    users: list[Schema1493]
    teams: list[Schema1496]

    def to_dict(self) -> dict[str, Any]:
        collection_id = self.collection_id

        collection_name = self.collection_name

        visibility = self.visibility.value

        users = []
        for componentsschemas_schema1492_item_data in self.users:
            componentsschemas_schema1492_item = componentsschemas_schema1492_item_data.to_dict()
            users.append(componentsschemas_schema1492_item)

        teams = []
        for componentsschemas_schema1495_item_data in self.teams:
            componentsschemas_schema1495_item = componentsschemas_schema1495_item_data.to_dict()
            teams.append(componentsschemas_schema1495_item)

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
        from ..models.schema_1493 import Schema1493
        from ..models.schema_1496 import Schema1496

        d = dict(src_dict)
        collection_id = d.pop("collectionId")

        collection_name = d.pop("collectionName")

        visibility = Schema1430(d.pop("visibility"))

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

        schema_1500 = cls(
            collection_id=collection_id,
            collection_name=collection_name,
            visibility=visibility,
            users=users,
            teams=teams,
        )

        return schema_1500
