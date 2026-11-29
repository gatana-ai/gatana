from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define

from ..models.schema_1411 import Schema1411

if TYPE_CHECKING:
    from ..models.schema_1474 import Schema1474
    from ..models.schema_1477 import Schema1477


T = TypeVar("T", bound="Schema1481")


@_attrs_define
class Schema1481:
    """
    Attributes:
        collection_id (str):
        collection_name (str):
        visibility (Schema1411):
        users (list[Schema1474]): User accounts with access, oldest share first
        teams (list[Schema1477]): Teams with access, oldest share first; every member of a team has it
    """

    collection_id: str
    collection_name: str
    visibility: Schema1411
    users: list[Schema1474]
    teams: list[Schema1477]

    def to_dict(self) -> dict[str, Any]:
        collection_id = self.collection_id

        collection_name = self.collection_name

        visibility = self.visibility.value

        users = []
        for componentsschemas_schema1473_item_data in self.users:
            componentsschemas_schema1473_item = componentsschemas_schema1473_item_data.to_dict()
            users.append(componentsschemas_schema1473_item)

        teams = []
        for componentsschemas_schema1476_item_data in self.teams:
            componentsschemas_schema1476_item = componentsschemas_schema1476_item_data.to_dict()
            teams.append(componentsschemas_schema1476_item)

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
        from ..models.schema_1474 import Schema1474
        from ..models.schema_1477 import Schema1477

        d = dict(src_dict)
        collection_id = d.pop("collectionId")

        collection_name = d.pop("collectionName")

        visibility = Schema1411(d.pop("visibility"))

        users = []
        _users = d.pop("users")
        for componentsschemas_schema1473_item_data in _users:
            componentsschemas_schema1473_item = Schema1474.from_dict(componentsschemas_schema1473_item_data)

            users.append(componentsschemas_schema1473_item)

        teams = []
        _teams = d.pop("teams")
        for componentsschemas_schema1476_item_data in _teams:
            componentsschemas_schema1476_item = Schema1477.from_dict(componentsschemas_schema1476_item_data)

            teams.append(componentsschemas_schema1476_item)

        schema_1481 = cls(
            collection_id=collection_id,
            collection_name=collection_name,
            visibility=visibility,
            users=users,
            teams=teams,
        )

        return schema_1481
