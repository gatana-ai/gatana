from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define

if TYPE_CHECKING:
    from ..models.schema_1313 import Schema1313
    from ..models.schema_1318 import Schema1318


T = TypeVar("T", bound="ProfileAssignmentsResponse")


@_attrs_define
class ProfileAssignmentsResponse:
    """
    Attributes:
        accounts (list[Schema1313]): Users directly assigned to the profile
        teams (list[Schema1318]): Teams assigned to the profile
    """

    accounts: list[Schema1313]
    teams: list[Schema1318]

    def to_dict(self) -> dict[str, Any]:
        accounts = []
        for componentsschemas_schema1312_item_data in self.accounts:
            componentsschemas_schema1312_item = componentsschemas_schema1312_item_data.to_dict()
            accounts.append(componentsschemas_schema1312_item)

        teams = []
        for componentsschemas_schema1317_item_data in self.teams:
            componentsschemas_schema1317_item = componentsschemas_schema1317_item_data.to_dict()
            teams.append(componentsschemas_schema1317_item)

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "accounts": accounts,
                "teams": teams,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.schema_1313 import Schema1313
        from ..models.schema_1318 import Schema1318

        d = dict(src_dict)
        accounts = []
        _accounts = d.pop("accounts")
        for componentsschemas_schema1312_item_data in _accounts:
            componentsschemas_schema1312_item = Schema1313.from_dict(componentsschemas_schema1312_item_data)

            accounts.append(componentsschemas_schema1312_item)

        teams = []
        _teams = d.pop("teams")
        for componentsschemas_schema1317_item_data in _teams:
            componentsschemas_schema1317_item = Schema1318.from_dict(componentsschemas_schema1317_item_data)

            teams.append(componentsschemas_schema1317_item)

        profile_assignments_response = cls(
            accounts=accounts,
            teams=teams,
        )

        return profile_assignments_response
