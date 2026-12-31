from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define

if TYPE_CHECKING:
    from ..models.email_domain_check_failure import EmailDomainCheckFailure
    from ..models.email_domain_response import EmailDomainResponse


T = TypeVar("T", bound="CheckEmailDomainResponse")


@_attrs_define
class CheckEmailDomainResponse:
    """
    Attributes:
        email_domain (EmailDomainResponse):
        failure (EmailDomainCheckFailure | None): Null if the domain is verified
    """

    email_domain: EmailDomainResponse
    failure: EmailDomainCheckFailure | None

    def to_dict(self) -> dict[str, Any]:
        from ..models.email_domain_check_failure import EmailDomainCheckFailure

        email_domain = self.email_domain.to_dict()

        failure: dict[str, Any] | None
        if isinstance(self.failure, EmailDomainCheckFailure):
            failure = self.failure.to_dict()
        else:
            failure = self.failure

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "emailDomain": email_domain,
                "failure": failure,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.email_domain_check_failure import EmailDomainCheckFailure
        from ..models.email_domain_response import EmailDomainResponse

        d = dict(src_dict)
        email_domain = EmailDomainResponse.from_dict(d.pop("emailDomain"))

        def _parse_failure(data: object) -> EmailDomainCheckFailure | None:
            if data is None:
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                componentsschemas_schema1559_type_0 = EmailDomainCheckFailure.from_dict(data)

                return componentsschemas_schema1559_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(EmailDomainCheckFailure | None, data)

        failure = _parse_failure(d.pop("failure"))

        check_email_domain_response = cls(
            email_domain=email_domain,
            failure=failure,
        )

        return check_email_domain_response
