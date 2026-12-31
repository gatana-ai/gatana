from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define

if TYPE_CHECKING:
    from ..models.schema_1552 import Schema1552


T = TypeVar("T", bound="EmailDomainResponse")


@_attrs_define
class EmailDomainResponse:
    """
    Attributes:
        id (str): ID of the email domain
        domain (str): Lowercase domain name in ASCII format
        record (Schema1552): DNS record for domain verification
        verified_at (None | str): When Gatana verified the domain, or null if it is not verified
        created_at (str): When the domain was added
    """

    id: str
    domain: str
    record: Schema1552
    verified_at: None | str
    created_at: str

    def to_dict(self) -> dict[str, Any]:
        id = self.id

        domain = self.domain

        record = self.record.to_dict()

        verified_at: None | str
        verified_at = self.verified_at

        created_at = self.created_at

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "id": id,
                "domain": domain,
                "record": record,
                "verifiedAt": verified_at,
                "createdAt": created_at,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.schema_1552 import Schema1552

        d = dict(src_dict)
        id = d.pop("id")

        domain = d.pop("domain")

        record = Schema1552.from_dict(d.pop("record"))

        def _parse_verified_at(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        verified_at = _parse_verified_at(d.pop("verifiedAt"))

        created_at = d.pop("createdAt")

        email_domain_response = cls(
            id=id,
            domain=domain,
            record=record,
            verified_at=verified_at,
            created_at=created_at,
        )

        return email_domain_response
