from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.schema_195 import Schema195
from ..models.schema_211 import Schema211
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.email_transport_config import EmailTransportConfig
    from ..models.hosted_transport_config import HostedTransportConfig
    from ..models.http_streaming_transport_config import HttpStreamingTransportConfig
    from ..models.open_api_transport_config import OpenApiTransportConfig
    from ..models.schema_55 import Schema55
    from ..models.schema_100 import Schema100
    from ..models.schema_154 import Schema154
    from ..models.schema_174 import Schema174
    from ..models.schema_197 import Schema197
    from ..models.schema_201 import Schema201
    from ..models.sse_transport_config import SseTransportConfig
    from ..models.stdio_transport_config import StdioTransportConfig


T = TypeVar("T", bound="UpdateServerRequest")


@_attrs_define
class UpdateServerRequest:
    """
    Attributes:
        slug (str | Unset):
        description (str | Unset): Human-readable description of the server
        url (str | Unset):
        authorization (Schema55 | Unset):
        transport_config (EmailTransportConfig | HostedTransportConfig | HttpStreamingTransportConfig |
            OpenApiTransportConfig | Schema100 | SseTransportConfig | StdioTransportConfig | Unset): Transport configuration
            used to connect to the server
        oauth_metadata (None | Schema154 | Unset): Partial OAuth metadata to apply, or null to clear it
        oauth_client_configuration (None | Schema174 | Unset): Partial OAuth client configuration to apply, or null to
            clear it
        timeout_protocol (int | Unset): Timeout in seconds for a single protocol request to the server
        timeout_total (int | Unset): Total timeout in seconds for a tool call, including progress notifications
        reset_timeout_on_progress_notification (bool | Unset): Whether a progress notification resets the protocol
            timeout
        is_output_compression_enabled (bool | Unset): Whether large tool outputs are compressed before they are returned
            to the client
        is_output_compression_transform_enabled (bool | Unset): Whether the compression transform step is applied to
            tool outputs
        output_compression_threshold_bytes (int | Unset): Minimum output size in bytes before compression is applied
        is_skill_serving_enabled (bool | Unset): Whether to serve this server's MCP skills to agents with access to the
            server
        is_app_serving_enabled (bool | Unset): Whether clients can open MCP Apps from this server
        code_mode_listed_tools (Schema195 | Unset): Tools of this server that a Code Mode session lists for a client
            that supports MCP Apps. "app-tools" lists the tools with an app. "all-tools" lists every tool. "no-tools" lists
            none, so the apps of this server do not open in Code Mode. Has an effect only when isAppServingEnabled is true
            and the server has a tool with an app
        firewall_rules (list[Schema197] | Unset): Rules in order. Rules with a condition run before the call and the
            first deny stops it. A rule with a protection replaces the default of that protection for its tools
        protections (Schema201 | Unset): Built-in protections of the server. A missing protection is off
        visibility (Schema211 | Unset):
    """

    slug: str | Unset = UNSET
    description: str | Unset = UNSET
    url: str | Unset = UNSET
    authorization: Schema55 | Unset = UNSET
    transport_config: (
        EmailTransportConfig
        | HostedTransportConfig
        | HttpStreamingTransportConfig
        | OpenApiTransportConfig
        | Schema100
        | SseTransportConfig
        | StdioTransportConfig
        | Unset
    ) = UNSET
    oauth_metadata: None | Schema154 | Unset = UNSET
    oauth_client_configuration: None | Schema174 | Unset = UNSET
    timeout_protocol: int | Unset = UNSET
    timeout_total: int | Unset = UNSET
    reset_timeout_on_progress_notification: bool | Unset = UNSET
    is_output_compression_enabled: bool | Unset = UNSET
    is_output_compression_transform_enabled: bool | Unset = UNSET
    output_compression_threshold_bytes: int | Unset = UNSET
    is_skill_serving_enabled: bool | Unset = UNSET
    is_app_serving_enabled: bool | Unset = UNSET
    code_mode_listed_tools: Schema195 | Unset = UNSET
    firewall_rules: list[Schema197] | Unset = UNSET
    protections: Schema201 | Unset = UNSET
    visibility: Schema211 | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        from ..models.hosted_transport_config import HostedTransportConfig
        from ..models.http_streaming_transport_config import HttpStreamingTransportConfig
        from ..models.open_api_transport_config import OpenApiTransportConfig
        from ..models.schema_100 import Schema100
        from ..models.schema_154 import Schema154
        from ..models.schema_174 import Schema174
        from ..models.sse_transport_config import SseTransportConfig
        from ..models.stdio_transport_config import StdioTransportConfig

        slug = self.slug

        description = self.description

        url = self.url

        authorization: dict[str, Any] | Unset = UNSET
        if not isinstance(self.authorization, Unset):
            authorization = self.authorization.to_dict()

        transport_config: dict[str, Any] | Unset
        if isinstance(self.transport_config, Unset):
            transport_config = UNSET
        elif isinstance(self.transport_config, HttpStreamingTransportConfig):
            transport_config = self.transport_config.to_dict()
        elif isinstance(self.transport_config, StdioTransportConfig):
            transport_config = self.transport_config.to_dict()
        elif isinstance(self.transport_config, SseTransportConfig):
            transport_config = self.transport_config.to_dict()
        elif isinstance(self.transport_config, Schema100):
            transport_config = self.transport_config.to_dict()
        elif isinstance(self.transport_config, HostedTransportConfig):
            transport_config = self.transport_config.to_dict()
        elif isinstance(self.transport_config, OpenApiTransportConfig):
            transport_config = self.transport_config.to_dict()
        else:
            transport_config = self.transport_config.to_dict()

        oauth_metadata: dict[str, Any] | None | Unset
        if isinstance(self.oauth_metadata, Unset):
            oauth_metadata = UNSET
        elif isinstance(self.oauth_metadata, Schema154):
            oauth_metadata = self.oauth_metadata.to_dict()
        else:
            oauth_metadata = self.oauth_metadata

        oauth_client_configuration: dict[str, Any] | None | Unset
        if isinstance(self.oauth_client_configuration, Unset):
            oauth_client_configuration = UNSET
        elif isinstance(self.oauth_client_configuration, Schema174):
            oauth_client_configuration = self.oauth_client_configuration.to_dict()
        else:
            oauth_client_configuration = self.oauth_client_configuration

        timeout_protocol = self.timeout_protocol

        timeout_total = self.timeout_total

        reset_timeout_on_progress_notification = self.reset_timeout_on_progress_notification

        is_output_compression_enabled = self.is_output_compression_enabled

        is_output_compression_transform_enabled = self.is_output_compression_transform_enabled

        output_compression_threshold_bytes = self.output_compression_threshold_bytes

        is_skill_serving_enabled = self.is_skill_serving_enabled

        is_app_serving_enabled = self.is_app_serving_enabled

        code_mode_listed_tools: str | Unset = UNSET
        if not isinstance(self.code_mode_listed_tools, Unset):
            code_mode_listed_tools = self.code_mode_listed_tools.value

        firewall_rules: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.firewall_rules, Unset):
            firewall_rules = []
            for componentsschemas_schema196_item_data in self.firewall_rules:
                componentsschemas_schema196_item = componentsschemas_schema196_item_data.to_dict()
                firewall_rules.append(componentsschemas_schema196_item)

        protections: dict[str, Any] | Unset = UNSET
        if not isinstance(self.protections, Unset):
            protections = self.protections.to_dict()

        visibility: str | Unset = UNSET
        if not isinstance(self.visibility, Unset):
            visibility = self.visibility.value

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if slug is not UNSET:
            field_dict["slug"] = slug
        if description is not UNSET:
            field_dict["description"] = description
        if url is not UNSET:
            field_dict["url"] = url
        if authorization is not UNSET:
            field_dict["authorization"] = authorization
        if transport_config is not UNSET:
            field_dict["transportConfig"] = transport_config
        if oauth_metadata is not UNSET:
            field_dict["oauthMetadata"] = oauth_metadata
        if oauth_client_configuration is not UNSET:
            field_dict["oauthClientConfiguration"] = oauth_client_configuration
        if timeout_protocol is not UNSET:
            field_dict["timeoutProtocol"] = timeout_protocol
        if timeout_total is not UNSET:
            field_dict["timeoutTotal"] = timeout_total
        if reset_timeout_on_progress_notification is not UNSET:
            field_dict["resetTimeoutOnProgressNotification"] = reset_timeout_on_progress_notification
        if is_output_compression_enabled is not UNSET:
            field_dict["isOutputCompressionEnabled"] = is_output_compression_enabled
        if is_output_compression_transform_enabled is not UNSET:
            field_dict["isOutputCompressionTransformEnabled"] = is_output_compression_transform_enabled
        if output_compression_threshold_bytes is not UNSET:
            field_dict["outputCompressionThresholdBytes"] = output_compression_threshold_bytes
        if is_skill_serving_enabled is not UNSET:
            field_dict["isSkillServingEnabled"] = is_skill_serving_enabled
        if is_app_serving_enabled is not UNSET:
            field_dict["isAppServingEnabled"] = is_app_serving_enabled
        if code_mode_listed_tools is not UNSET:
            field_dict["codeModeListedTools"] = code_mode_listed_tools
        if firewall_rules is not UNSET:
            field_dict["firewallRules"] = firewall_rules
        if protections is not UNSET:
            field_dict["protections"] = protections
        if visibility is not UNSET:
            field_dict["visibility"] = visibility

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.email_transport_config import EmailTransportConfig
        from ..models.hosted_transport_config import HostedTransportConfig
        from ..models.http_streaming_transport_config import HttpStreamingTransportConfig
        from ..models.open_api_transport_config import OpenApiTransportConfig
        from ..models.schema_55 import Schema55
        from ..models.schema_100 import Schema100
        from ..models.schema_154 import Schema154
        from ..models.schema_174 import Schema174
        from ..models.schema_197 import Schema197
        from ..models.schema_201 import Schema201
        from ..models.sse_transport_config import SseTransportConfig
        from ..models.stdio_transport_config import StdioTransportConfig

        d = dict(src_dict)
        slug = d.pop("slug", UNSET)

        description = d.pop("description", UNSET)

        url = d.pop("url", UNSET)

        _authorization = d.pop("authorization", UNSET)
        authorization: Schema55 | Unset
        if isinstance(_authorization, Unset):
            authorization = UNSET
        else:
            authorization = Schema55.from_dict(_authorization)

        def _parse_transport_config(
            data: object,
        ) -> (
            EmailTransportConfig
            | HostedTransportConfig
            | HttpStreamingTransportConfig
            | OpenApiTransportConfig
            | Schema100
            | SseTransportConfig
            | StdioTransportConfig
            | Unset
        ):
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                componentsschemas_schema63_type_0 = HttpStreamingTransportConfig.from_dict(data)

                return componentsschemas_schema63_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                componentsschemas_schema63_type_1 = StdioTransportConfig.from_dict(data)

                return componentsschemas_schema63_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                componentsschemas_schema63_type_2 = SseTransportConfig.from_dict(data)

                return componentsschemas_schema63_type_2
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                componentsschemas_schema63_type_3 = Schema100.from_dict(data)

                return componentsschemas_schema63_type_3
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                componentsschemas_schema63_type_4 = HostedTransportConfig.from_dict(data)

                return componentsschemas_schema63_type_4
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                componentsschemas_schema63_type_5 = OpenApiTransportConfig.from_dict(data)

                return componentsschemas_schema63_type_5
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            if not isinstance(data, dict):
                raise TypeError()
            componentsschemas_schema63_type_6 = EmailTransportConfig.from_dict(data)

            return componentsschemas_schema63_type_6

        transport_config = _parse_transport_config(d.pop("transportConfig", UNSET))

        def _parse_oauth_metadata(data: object) -> None | Schema154 | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                componentsschemas_schema153_type_0 = Schema154.from_dict(data)

                return componentsschemas_schema153_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | Schema154 | Unset, data)

        oauth_metadata = _parse_oauth_metadata(d.pop("oauthMetadata", UNSET))

        def _parse_oauth_client_configuration(data: object) -> None | Schema174 | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                componentsschemas_schema173_type_0 = Schema174.from_dict(data)

                return componentsschemas_schema173_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | Schema174 | Unset, data)

        oauth_client_configuration = _parse_oauth_client_configuration(d.pop("oauthClientConfiguration", UNSET))

        timeout_protocol = d.pop("timeoutProtocol", UNSET)

        timeout_total = d.pop("timeoutTotal", UNSET)

        reset_timeout_on_progress_notification = d.pop("resetTimeoutOnProgressNotification", UNSET)

        is_output_compression_enabled = d.pop("isOutputCompressionEnabled", UNSET)

        is_output_compression_transform_enabled = d.pop("isOutputCompressionTransformEnabled", UNSET)

        output_compression_threshold_bytes = d.pop("outputCompressionThresholdBytes", UNSET)

        is_skill_serving_enabled = d.pop("isSkillServingEnabled", UNSET)

        is_app_serving_enabled = d.pop("isAppServingEnabled", UNSET)

        _code_mode_listed_tools = d.pop("codeModeListedTools", UNSET)
        code_mode_listed_tools: Schema195 | Unset
        if isinstance(_code_mode_listed_tools, Unset):
            code_mode_listed_tools = UNSET
        else:
            code_mode_listed_tools = Schema195(_code_mode_listed_tools)

        _firewall_rules = d.pop("firewallRules", UNSET)
        firewall_rules: list[Schema197] | Unset = UNSET
        if _firewall_rules is not UNSET:
            firewall_rules = []
            for componentsschemas_schema196_item_data in _firewall_rules:
                componentsschemas_schema196_item = Schema197.from_dict(componentsschemas_schema196_item_data)

                firewall_rules.append(componentsschemas_schema196_item)

        _protections = d.pop("protections", UNSET)
        protections: Schema201 | Unset
        if isinstance(_protections, Unset):
            protections = UNSET
        else:
            protections = Schema201.from_dict(_protections)

        _visibility = d.pop("visibility", UNSET)
        visibility: Schema211 | Unset
        if isinstance(_visibility, Unset):
            visibility = UNSET
        else:
            visibility = Schema211(_visibility)

        update_server_request = cls(
            slug=slug,
            description=description,
            url=url,
            authorization=authorization,
            transport_config=transport_config,
            oauth_metadata=oauth_metadata,
            oauth_client_configuration=oauth_client_configuration,
            timeout_protocol=timeout_protocol,
            timeout_total=timeout_total,
            reset_timeout_on_progress_notification=reset_timeout_on_progress_notification,
            is_output_compression_enabled=is_output_compression_enabled,
            is_output_compression_transform_enabled=is_output_compression_transform_enabled,
            output_compression_threshold_bytes=output_compression_threshold_bytes,
            is_skill_serving_enabled=is_skill_serving_enabled,
            is_app_serving_enabled=is_app_serving_enabled,
            code_mode_listed_tools=code_mode_listed_tools,
            firewall_rules=firewall_rules,
            protections=protections,
            visibility=visibility,
        )

        update_server_request.additional_properties = d
        return update_server_request

    @property
    def additional_keys(self) -> list[str]:
        return list(self.additional_properties.keys())

    def __getitem__(self, key: str) -> Any:
        return self.additional_properties[key]

    def __setitem__(self, key: str, value: Any) -> None:
        self.additional_properties[key] = value

    def __delitem__(self, key: str) -> None:
        del self.additional_properties[key]

    def __contains__(self, key: str) -> bool:
        return key in self.additional_properties
