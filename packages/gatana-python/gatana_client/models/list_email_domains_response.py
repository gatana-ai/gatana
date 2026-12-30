from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define

if TYPE_CHECKING:
    from ..models.email_domain_response import EmailDomainResponse


T = TypeVar("T", bound="ListEmailDomainsResponse")


@_attrs_define
class ListEmailDomainsResponse:
    """
    Attributes:
        email_domains (list[EmailDomainResponse]): Email domains of the organization
    """

    email_domains: list[EmailDomainResponse]

    def to_dict(self) -> dict[str, Any]:
        email_domains = []
        for componentsschemas_schema1547_item_data in self.email_domains:
            componentsschemas_schema1547_item = componentsschemas_schema1547_item_data.to_dict()
            email_domains.append(componentsschemas_schema1547_item)

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "emailDomains": email_domains,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.email_domain_response import EmailDomainResponse

        d = dict(src_dict)
        email_domains = []
        _email_domains = d.pop("emailDomains")
        for componentsschemas_schema1547_item_data in _email_domains:
            componentsschemas_schema1547_item = EmailDomainResponse.from_dict(componentsschemas_schema1547_item_data)

            email_domains.append(componentsschemas_schema1547_item)

        list_email_domains_response = cls(
            email_domains=email_domains,
        )

        return list_email_domains_response
