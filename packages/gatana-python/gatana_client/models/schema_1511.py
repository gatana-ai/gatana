from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define

from ..models.schema_1437 import Schema1437

if TYPE_CHECKING:
    from ..models.schema_1504 import Schema1504
    from ..models.schema_1507 import Schema1507


T = TypeVar("T", bound="Schema1511")


@_attrs_define
class Schema1511:
    """
    Attributes:
        collection_id (str):
        collection_name (str):
        visibility (Schema1437):
        users (list[Schema1504]): User accounts with access, oldest share first
        teams (list[Schema1507]): Teams with access, oldest share first; every member of a team has it
    """

    collection_id: str
    collection_name: str
    visibility: Schema1437
    users: list[Schema1504]
    teams: list[Schema1507]

    def to_dict(self) -> dict[str, Any]:
        collection_id = self.collection_id

        collection_name = self.collection_name

        visibility = self.visibility.value

        users = []
        for componentsschemas_schema1503_item_data in self.users:
            componentsschemas_schema1503_item = componentsschemas_schema1503_item_data.to_dict()
            users.append(componentsschemas_schema1503_item)

        teams = []
        for componentsschemas_schema1506_item_data in self.teams:
            componentsschemas_schema1506_item = componentsschemas_schema1506_item_data.to_dict()
            teams.append(componentsschemas_schema1506_item)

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
        from ..models.schema_1504 import Schema1504
        from ..models.schema_1507 import Schema1507

        d = dict(src_dict)
        collection_id = d.pop("collectionId")

        collection_name = d.pop("collectionName")

        visibility = Schema1437(d.pop("visibility"))

        users = []
        _users = d.pop("users")
        for componentsschemas_schema1503_item_data in _users:
            componentsschemas_schema1503_item = Schema1504.from_dict(componentsschemas_schema1503_item_data)

            users.append(componentsschemas_schema1503_item)

        teams = []
        _teams = d.pop("teams")
        for componentsschemas_schema1506_item_data in _teams:
            componentsschemas_schema1506_item = Schema1507.from_dict(componentsschemas_schema1506_item_data)

            teams.append(componentsschemas_schema1506_item)

        schema_1511 = cls(
            collection_id=collection_id,
            collection_name=collection_name,
            visibility=visibility,
            users=users,
            teams=teams,
        )

        return schema_1511
