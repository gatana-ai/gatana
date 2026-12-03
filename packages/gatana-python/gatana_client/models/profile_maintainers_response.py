from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define

if TYPE_CHECKING:
    from ..models.schema_1293 import Schema1293


T = TypeVar("T", bound="ProfileMaintainersResponse")


@_attrs_define
class ProfileMaintainersResponse:
    """
    Attributes:
        maintainers (list[Schema1293]): Users who maintain the profile
    """

    maintainers: list[Schema1293]

    def to_dict(self) -> dict[str, Any]:
        maintainers = []
        for componentsschemas_schema1292_item_data in self.maintainers:
            componentsschemas_schema1292_item = componentsschemas_schema1292_item_data.to_dict()
            maintainers.append(componentsschemas_schema1292_item)

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "maintainers": maintainers,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.schema_1293 import Schema1293

        d = dict(src_dict)
        maintainers = []
        _maintainers = d.pop("maintainers")
        for componentsschemas_schema1292_item_data in _maintainers:
            componentsschemas_schema1292_item = Schema1293.from_dict(componentsschemas_schema1292_item_data)

            maintainers.append(componentsschemas_schema1292_item)

        profile_maintainers_response = cls(
            maintainers=maintainers,
        )

        return profile_maintainers_response
