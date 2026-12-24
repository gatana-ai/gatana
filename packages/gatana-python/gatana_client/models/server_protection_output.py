from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define

from ..models.schema_781 import Schema781
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.schema_782 import Schema782
    from ..models.schema_785 import Schema785


T = TypeVar("T", bound="ServerProtectionOutput")


@_attrs_define
class ServerProtectionOutput:
    """
    Attributes:
        mode (Schema781):
        settings (Schema785):
        actions (Schema782 | Unset): Actions for On mode. Missing targets use organization defaults or built-in values
    """

    mode: Schema781
    settings: Schema785
    actions: Schema782 | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        mode = self.mode.value

        settings = self.settings.to_dict()

        actions: dict[str, Any] | Unset = UNSET
        if not isinstance(self.actions, Unset):
            actions = self.actions.to_dict()

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "mode": mode,
                "settings": settings,
            }
        )
        if actions is not UNSET:
            field_dict["actions"] = actions

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.schema_782 import Schema782
        from ..models.schema_785 import Schema785

        d = dict(src_dict)
        mode = Schema781(d.pop("mode"))

        settings = Schema785.from_dict(d.pop("settings"))

        _actions = d.pop("actions", UNSET)
        actions: Schema782 | Unset
        if isinstance(_actions, Unset):
            actions = UNSET
        else:
            actions = Schema782.from_dict(_actions)

        server_protection_output = cls(
            mode=mode,
            settings=settings,
            actions=actions,
        )

        return server_protection_output
