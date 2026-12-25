from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, Literal, TypeVar, cast

from attrs import define as _attrs_define

from ..models.schema_618 import Schema618
from ..models.tool_refresh_credential_policy import ToolRefreshCredentialPolicy
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.schema_625 import Schema625


T = TypeVar("T", bound="ServerAuthorization")


@_attrs_define
class ServerAuthorization:
    """
    Attributes:
        method (Schema618): Authorization method that the server uses
        credentials_scope (Literal['server'] | Literal['user']): Whether credentials are shared for the whole server or
            stored per user
        tool_refresh_credential_policy (ToolRefreshCredentialPolicy):
        apikeys (list[str] | Unset):
        token_exchange (Schema625 | Unset):
    """

    method: Schema618
    credentials_scope: Literal["server"] | Literal["user"]
    tool_refresh_credential_policy: ToolRefreshCredentialPolicy
    apikeys: list[str] | Unset = UNSET
    token_exchange: Schema625 | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        method = self.method.value

        credentials_scope: Literal["server"] | Literal["user"]
        credentials_scope = self.credentials_scope

        tool_refresh_credential_policy = self.tool_refresh_credential_policy.value

        apikeys: list[str] | Unset = UNSET
        if not isinstance(self.apikeys, Unset):
            apikeys = self.apikeys

        token_exchange: dict[str, Any] | Unset = UNSET
        if not isinstance(self.token_exchange, Unset):
            token_exchange = self.token_exchange.to_dict()

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "method": method,
                "credentialsScope": credentials_scope,
                "toolRefreshCredentialPolicy": tool_refresh_credential_policy,
            }
        )
        if apikeys is not UNSET:
            field_dict["apikeys"] = apikeys
        if token_exchange is not UNSET:
            field_dict["tokenExchange"] = token_exchange

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.schema_625 import Schema625

        d = dict(src_dict)
        method = Schema618(d.pop("method"))

        def _parse_credentials_scope(data: object) -> Literal["server"] | Literal["user"]:
            componentsschemas_schema619_type_0 = cast(Literal["server"], data)
            if componentsschemas_schema619_type_0 != "server":
                raise ValueError(
                    f"/components/schemas/__schema619_type_0 must match const 'server', got '{componentsschemas_schema619_type_0}'"
                )
            return componentsschemas_schema619_type_0
            componentsschemas_schema619_type_1 = cast(Literal["user"], data)
            if componentsschemas_schema619_type_1 != "user":
                raise ValueError(
                    f"/components/schemas/__schema619_type_1 must match const 'user', got '{componentsschemas_schema619_type_1}'"
                )
            return componentsschemas_schema619_type_1

        credentials_scope = _parse_credentials_scope(d.pop("credentialsScope"))

        tool_refresh_credential_policy = ToolRefreshCredentialPolicy(d.pop("toolRefreshCredentialPolicy"))

        apikeys = cast(list[str], d.pop("apikeys", UNSET))

        _token_exchange = d.pop("tokenExchange", UNSET)
        token_exchange: Schema625 | Unset
        if isinstance(_token_exchange, Unset):
            token_exchange = UNSET
        else:
            token_exchange = Schema625.from_dict(_token_exchange)

        server_authorization = cls(
            method=method,
            credentials_scope=credentials_scope,
            tool_refresh_credential_policy=tool_refresh_credential_policy,
            apikeys=apikeys,
            token_exchange=token_exchange,
        )

        return server_authorization
