from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define

from ..models.schema_1439 import Schema1439

if TYPE_CHECKING:
    from ..models.schema_1506 import Schema1506
    from ..models.schema_1509 import Schema1509


T = TypeVar("T", bound="Schema1513")


@_attrs_define
class Schema1513:
    """
    Attributes:
        collection_id (str):
        collection_name (str):
        visibility (Schema1439):
        users (list[Schema1506]): User accounts with access, oldest share first
        teams (list[Schema1509]): Teams with access, oldest share first; every member of a team has it
    """

    collection_id: str
    collection_name: str
    visibility: Schema1439
    users: list[Schema1506]
    teams: list[Schema1509]

    def to_dict(self) -> dict[str, Any]:
        collection_id = self.collection_id

        collection_name = self.collection_name

        visibility = self.visibility.value

        users = []
        for componentsschemas_schema1505_item_data in self.users:
            componentsschemas_schema1505_item = componentsschemas_schema1505_item_data.to_dict()
            users.append(componentsschemas_schema1505_item)

        teams = []
        for componentsschemas_schema1508_item_data in self.teams:
            componentsschemas_schema1508_item = componentsschemas_schema1508_item_data.to_dict()
            teams.append(componentsschemas_schema1508_item)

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
        from ..models.schema_1506 import Schema1506
        from ..models.schema_1509 import Schema1509

        d = dict(src_dict)
        collection_id = d.pop("collectionId")

        collection_name = d.pop("collectionName")

        visibility = Schema1439(d.pop("visibility"))

        users = []
        _users = d.pop("users")
        for componentsschemas_schema1505_item_data in _users:
            componentsschemas_schema1505_item = Schema1506.from_dict(componentsschemas_schema1505_item_data)

            users.append(componentsschemas_schema1505_item)

        teams = []
        _teams = d.pop("teams")
        for componentsschemas_schema1508_item_data in _teams:
            componentsschemas_schema1508_item = Schema1509.from_dict(componentsschemas_schema1508_item_data)

            teams.append(componentsschemas_schema1508_item)

        schema_1513 = cls(
            collection_id=collection_id,
            collection_name=collection_name,
            visibility=visibility,
            users=users,
            teams=teams,
        )

        return schema_1513
