from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define

from ..models.schema_1560 import Schema1560

T = TypeVar("T", bound="EmailDomainCheckFailure")


@_attrs_define
class EmailDomainCheckFailure:
    """
    Attributes:
        reason (Schema1560): Why the check did not find the expected record
        message (str): Why verification failed and what the owner can do next
    """

    reason: Schema1560
    message: str

    def to_dict(self) -> dict[str, Any]:
        reason = self.reason.value

        message = self.message

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "reason": reason,
                "message": message,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        reason = Schema1560(d.pop("reason"))

        message = d.pop("message")

        email_domain_check_failure = cls(
            reason=reason,
            message=message,
        )

        return email_domain_check_failure
