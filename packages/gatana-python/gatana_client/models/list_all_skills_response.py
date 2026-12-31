from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define

if TYPE_CHECKING:
    from ..models.schema_1489_item import Schema1489Item


T = TypeVar("T", bound="ListAllSkillsResponse")


@_attrs_define
class ListAllSkillsResponse:
    """
    Attributes:
        skills (list[Schema1489Item]):
    """

    skills: list[Schema1489Item]

    def to_dict(self) -> dict[str, Any]:
        skills = []
        for componentsschemas_schema1489_item_data in self.skills:
            componentsschemas_schema1489_item = componentsschemas_schema1489_item_data.to_dict()
            skills.append(componentsschemas_schema1489_item)

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "skills": skills,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.schema_1489_item import Schema1489Item

        d = dict(src_dict)
        skills = []
        _skills = d.pop("skills")
        for componentsschemas_schema1489_item_data in _skills:
            componentsschemas_schema1489_item = Schema1489Item.from_dict(componentsschemas_schema1489_item_data)

            skills.append(componentsschemas_schema1489_item)

        list_all_skills_response = cls(
            skills=skills,
        )

        return list_all_skills_response
