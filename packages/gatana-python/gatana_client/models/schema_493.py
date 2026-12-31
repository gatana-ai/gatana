from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define

from ..models.schema_490 import Schema490
from ..models.schema_491 import Schema491
from ..types import UNSET, Unset

T = TypeVar("T", bound="Schema493")


@_attrs_define
class Schema493:
    """
    Attributes:
        status (Schema490): The organization can use an `available` feature. The plan excludes an `upgrade` feature. An
            `unavailable` feature has a missing requirement or a switch that is off
        reason (Schema491 | Unset): The missing installation requirement or the switch that is off
    """

    status: Schema490
    reason: Schema491 | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        status = self.status.value

        reason: str | Unset = UNSET
        if not isinstance(self.reason, Unset):
            reason = self.reason.value

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "status": status,
            }
        )
        if reason is not UNSET:
            field_dict["reason"] = reason

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        status = Schema490(d.pop("status"))

        _reason = d.pop("reason", UNSET)
        reason: Schema491 | Unset
        if isinstance(_reason, Unset):
            reason = UNSET
        else:
            reason = Schema491(_reason)

        schema_493 = cls(
            status=status,
            reason=reason,
        )

        return schema_493
