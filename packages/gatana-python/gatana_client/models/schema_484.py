from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define

from ..models.schema_485 import Schema485
from ..models.schema_486 import Schema486
from ..types import UNSET, Unset

T = TypeVar("T", bound="Schema484")


@_attrs_define
class Schema484:
    """
    Attributes:
        status (Schema485): available: the organization can use it. upgrade: the plan does not include it. unavailable:
            the installation cannot run it
        reason (Schema486 | Unset): The service or resource missing from the installation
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

        schema_484 = cls(
            status=status,
            reason=reason,
        )

        return schema_484
