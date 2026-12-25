from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define

from ..models.schema_485 import Schema485
from ..models.schema_486 import Schema486
from ..types import UNSET, Unset

T = TypeVar("T", bound="Schema490")


@_attrs_define
class Schema490:
    """
    Attributes:
        status (Schema485): The organization can use an `available` feature. The plan excludes an `upgrade` feature. An
            `unavailable` feature has a missing requirement or a switch that is off
        reason (Schema486 | Unset): The missing installation requirement or the switch that is off
    """

    status: Schema485
    reason: Schema486 | Unset = UNSET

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
        status = Schema485(d.pop("status"))

        _reason = d.pop("reason", UNSET)
        reason: Schema486 | Unset
        if isinstance(_reason, Unset):
            reason = UNSET
        else:
            reason = Schema486(_reason)

        schema_490 = cls(
            status=status,
            reason=reason,
        )

        return schema_490
