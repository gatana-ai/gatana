from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define

if TYPE_CHECKING:
    from ..models.schema_794 import Schema794
    from ..models.schema_798 import Schema798


T = TypeVar("T", bound="ResolvedProtection")


@_attrs_define
class ResolvedProtection:
    """
    Attributes:
        actions (Schema794): Actions for each supported target in On mode, regardless of the current mode
        settings (Schema798): The value and source of each option
    """

    actions: Schema794
    settings: Schema798

    def to_dict(self) -> dict[str, Any]:
        actions = self.actions.to_dict()

        settings = self.settings.to_dict()

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "actions": actions,
                "settings": settings,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.schema_794 import Schema794
        from ..models.schema_798 import Schema798

        d = dict(src_dict)
        actions = Schema794.from_dict(d.pop("actions"))

        settings = Schema798.from_dict(d.pop("settings"))

        resolved_protection = cls(
            actions=actions,
            settings=settings,
        )

        return resolved_protection
