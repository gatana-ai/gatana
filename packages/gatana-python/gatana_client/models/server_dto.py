from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define

from ..models.schema_741 import Schema741
from ..models.schema_758 import Schema758

if TYPE_CHECKING:
    from ..models.email_transport_config_output import EmailTransportConfigOutput
    from ..models.hosted_transport_config_output import HostedTransportConfigOutput
    from ..models.http_streaming_transport_config_output import HttpStreamingTransportConfigOutput
    from ..models.open_api_transport_config_output import OpenApiTransportConfigOutput
    from ..models.schema_607 import Schema607
    from ..models.schema_648 import Schema648
    from ..models.schema_749 import Schema749
    from ..models.schema_760 import Schema760
    from ..models.schema_764 import Schema764
    from ..models.schema_776 import Schema776
    from ..models.server_info import ServerInfo
    from ..models.server_o_auth_client_configuration import ServerOAuthClientConfiguration
    from ..models.server_o_auth_metadata import ServerOAuthMetadata
    from ..models.sse_transport_config_output import SseTransportConfigOutput
    from ..models.stdio_transport_config_output import StdioTransportConfigOutput


T = TypeVar("T", bound="ServerDto")


@_attrs_define
class ServerDto:
    """
    Attributes:
        id (str): Unique ID of the server
        slug (str): URL-friendly name of the server, unique within the tenant
        tenant_id (str): ID of the tenant that owns the server
        description (str): Human-readable description of the server
        authorization (Schema607):
        transport_config (EmailTransportConfigOutput | HostedTransportConfigOutput | HttpStreamingTransportConfigOutput
            | OpenApiTransportConfigOutput | Schema648 | SseTransportConfigOutput | StdioTransportConfigOutput): Transport
            configuration used to connect to the server
        oauth_client_configuration (None | ServerOAuthClientConfiguration): OAuth client configuration, or null when not
            configured
        oauth_metadata (None | ServerOAuthMetadata): Discovered OAuth metadata, or null when not discovered
        visibility (Schema741):
        is_enabled (bool): Whether the server is enabled
        last_tool_refresh_at (None | str): Time of the last tool refresh, or null if tools were never refreshed
        mcp_protocol_version (str): Last detected MCP protocol version, or an empty string if unknown
        mcp_protocol_detected_at (None | str): Time of the last MCP protocol detection, or null if unknown
        mcp_capabilities (None | Schema749): MCP capabilities from the last tool refresh. Extensions appear under
            "extensions". Null if no capabilities were recorded
        timeout_protocol (int): Timeout in seconds for a single protocol request to the server
        timeout_total (int): Total timeout in seconds for a tool call, including progress notifications
        reset_timeout_on_progress_notification (bool): Whether a progress notification resets the protocol timeout
        is_output_compression_enabled (bool): Whether large tool outputs are compressed before they are returned to the
            client
        is_output_compression_transform_enabled (bool): Whether the compression transform step is applied to tool
            outputs
        output_compression_threshold_bytes (int): Minimum output size in bytes before compression is applied
        is_skill_serving_enabled (bool): Whether to serve this server's MCP skills to agents with access to the server
        is_app_serving_enabled (bool): Whether clients can open MCP Apps from this server
        code_mode_listed_tools (Schema758): Tools of this server that a Code Mode session lists for a client that
            supports MCP Apps. "app-tools" lists the tools with an app. "all-tools" lists every tool. "no-tools" lists none,
            so the apps of this server do not open in Code Mode. Has an effect only when isAppServingEnabled is true and the
            server has a tool with an app
        firewall_rules (list[Schema760]): Rules in order. Rules with a condition run before the call and the first deny
            stops it. A rule with a protection replaces the default of that protection for its tools
        protections (Schema764): Built-in protections of the server. A missing protection is off
        created_at (str): Time when the server was created
        updated_at (str): Time when the server was last updated
        resolved_protections (Schema776):
        server_info (None | ServerInfo): Read-only. Null when the server omits metadata or uses MCP before 2026-07-28
        has_apps (bool): Read-only. True if an enabled tool visible to models opens an MCP App
        has_skills (bool): Read-only. True if the server has an attached skill or published one at the last tool refresh
    """

    id: str
    slug: str
    tenant_id: str
    description: str
    authorization: Schema607
    transport_config: (
        EmailTransportConfigOutput
        | HostedTransportConfigOutput
        | HttpStreamingTransportConfigOutput
        | OpenApiTransportConfigOutput
        | Schema648
        | SseTransportConfigOutput
        | StdioTransportConfigOutput
    )
    oauth_client_configuration: None | ServerOAuthClientConfiguration
    oauth_metadata: None | ServerOAuthMetadata
    visibility: Schema741
    is_enabled: bool
    last_tool_refresh_at: None | str
    mcp_protocol_version: str
    mcp_protocol_detected_at: None | str
    mcp_capabilities: None | Schema749
    timeout_protocol: int
    timeout_total: int
    reset_timeout_on_progress_notification: bool
    is_output_compression_enabled: bool
    is_output_compression_transform_enabled: bool
    output_compression_threshold_bytes: int
    is_skill_serving_enabled: bool
    is_app_serving_enabled: bool
    code_mode_listed_tools: Schema758
    firewall_rules: list[Schema760]
    protections: Schema764
    created_at: str
    updated_at: str
    resolved_protections: Schema776
    server_info: None | ServerInfo
    has_apps: bool
    has_skills: bool

    def to_dict(self) -> dict[str, Any]:
        from ..models.hosted_transport_config_output import HostedTransportConfigOutput
        from ..models.http_streaming_transport_config_output import HttpStreamingTransportConfigOutput
        from ..models.open_api_transport_config_output import OpenApiTransportConfigOutput
        from ..models.schema_648 import Schema648
        from ..models.schema_749 import Schema749
        from ..models.server_info import ServerInfo
        from ..models.server_o_auth_client_configuration import ServerOAuthClientConfiguration
        from ..models.server_o_auth_metadata import ServerOAuthMetadata
        from ..models.sse_transport_config_output import SseTransportConfigOutput
        from ..models.stdio_transport_config_output import StdioTransportConfigOutput

        id = self.id

        slug = self.slug

        tenant_id = self.tenant_id

        description = self.description

        authorization = self.authorization.to_dict()

        transport_config: dict[str, Any]
        if isinstance(self.transport_config, HttpStreamingTransportConfigOutput):
            transport_config = self.transport_config.to_dict()
        elif isinstance(self.transport_config, StdioTransportConfigOutput):
            transport_config = self.transport_config.to_dict()
        elif isinstance(self.transport_config, SseTransportConfigOutput):
            transport_config = self.transport_config.to_dict()
        elif isinstance(self.transport_config, Schema648):
            transport_config = self.transport_config.to_dict()
        elif isinstance(self.transport_config, HostedTransportConfigOutput):
            transport_config = self.transport_config.to_dict()
        elif isinstance(self.transport_config, OpenApiTransportConfigOutput):
            transport_config = self.transport_config.to_dict()
        else:
            transport_config = self.transport_config.to_dict()

        oauth_client_configuration: dict[str, Any] | None
        if isinstance(self.oauth_client_configuration, ServerOAuthClientConfiguration):
            oauth_client_configuration = self.oauth_client_configuration.to_dict()
        else:
            oauth_client_configuration = self.oauth_client_configuration

        oauth_metadata: dict[str, Any] | None
        if isinstance(self.oauth_metadata, ServerOAuthMetadata):
            oauth_metadata = self.oauth_metadata.to_dict()
        else:
            oauth_metadata = self.oauth_metadata

        visibility = self.visibility.value

        is_enabled = self.is_enabled

        last_tool_refresh_at: None | str
        last_tool_refresh_at = self.last_tool_refresh_at

        mcp_protocol_version = self.mcp_protocol_version

        mcp_protocol_detected_at: None | str
        mcp_protocol_detected_at = self.mcp_protocol_detected_at

        mcp_capabilities: dict[str, Any] | None
        if isinstance(self.mcp_capabilities, Schema749):
            mcp_capabilities = self.mcp_capabilities.to_dict()
        else:
            mcp_capabilities = self.mcp_capabilities

        timeout_protocol = self.timeout_protocol

        timeout_total = self.timeout_total

        reset_timeout_on_progress_notification = self.reset_timeout_on_progress_notification

        is_output_compression_enabled = self.is_output_compression_enabled

        is_output_compression_transform_enabled = self.is_output_compression_transform_enabled

        output_compression_threshold_bytes = self.output_compression_threshold_bytes

        is_skill_serving_enabled = self.is_skill_serving_enabled

        is_app_serving_enabled = self.is_app_serving_enabled

        code_mode_listed_tools = self.code_mode_listed_tools.value

        firewall_rules = []
        for componentsschemas_schema759_item_data in self.firewall_rules:
            componentsschemas_schema759_item = componentsschemas_schema759_item_data.to_dict()
            firewall_rules.append(componentsschemas_schema759_item)

        protections = self.protections.to_dict()

        created_at = self.created_at

        updated_at = self.updated_at

        resolved_protections = self.resolved_protections.to_dict()

        server_info: dict[str, Any] | None
        if isinstance(self.server_info, ServerInfo):
            server_info = self.server_info.to_dict()
        else:
            server_info = self.server_info

        has_apps = self.has_apps

        has_skills = self.has_skills

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "id": id,
                "slug": slug,
                "tenantId": tenant_id,
                "description": description,
                "authorization": authorization,
                "transportConfig": transport_config,
                "oauthClientConfiguration": oauth_client_configuration,
                "oauthMetadata": oauth_metadata,
                "visibility": visibility,
                "isEnabled": is_enabled,
                "lastToolRefreshAt": last_tool_refresh_at,
                "mcpProtocolVersion": mcp_protocol_version,
                "mcpProtocolDetectedAt": mcp_protocol_detected_at,
                "mcpCapabilities": mcp_capabilities,
                "timeoutProtocol": timeout_protocol,
                "timeoutTotal": timeout_total,
                "resetTimeoutOnProgressNotification": reset_timeout_on_progress_notification,
                "isOutputCompressionEnabled": is_output_compression_enabled,
                "isOutputCompressionTransformEnabled": is_output_compression_transform_enabled,
                "outputCompressionThresholdBytes": output_compression_threshold_bytes,
                "isSkillServingEnabled": is_skill_serving_enabled,
                "isAppServingEnabled": is_app_serving_enabled,
                "codeModeListedTools": code_mode_listed_tools,
                "firewallRules": firewall_rules,
                "protections": protections,
                "createdAt": created_at,
                "updatedAt": updated_at,
                "resolvedProtections": resolved_protections,
                "serverInfo": server_info,
                "hasApps": has_apps,
                "hasSkills": has_skills,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.email_transport_config_output import EmailTransportConfigOutput
        from ..models.hosted_transport_config_output import HostedTransportConfigOutput
        from ..models.http_streaming_transport_config_output import HttpStreamingTransportConfigOutput
        from ..models.open_api_transport_config_output import OpenApiTransportConfigOutput
        from ..models.schema_607 import Schema607
        from ..models.schema_648 import Schema648
        from ..models.schema_749 import Schema749
        from ..models.schema_760 import Schema760
        from ..models.schema_764 import Schema764
        from ..models.schema_776 import Schema776
        from ..models.server_info import ServerInfo
        from ..models.server_o_auth_client_configuration import ServerOAuthClientConfiguration
        from ..models.server_o_auth_metadata import ServerOAuthMetadata
        from ..models.sse_transport_config_output import SseTransportConfigOutput
        from ..models.stdio_transport_config_output import StdioTransportConfigOutput

        d = dict(src_dict)
        id = d.pop("id")

        slug = d.pop("slug")

        tenant_id = d.pop("tenantId")

        description = d.pop("description")

        authorization = Schema607.from_dict(d.pop("authorization"))

        def _parse_transport_config(
            data: object,
        ) -> (
            EmailTransportConfigOutput
            | HostedTransportConfigOutput
            | HttpStreamingTransportConfigOutput
            | OpenApiTransportConfigOutput
            | Schema648
            | SseTransportConfigOutput
            | StdioTransportConfigOutput
        ):
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                componentsschemas_schema615_type_0 = HttpStreamingTransportConfigOutput.from_dict(data)

                return componentsschemas_schema615_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                componentsschemas_schema615_type_1 = StdioTransportConfigOutput.from_dict(data)

                return componentsschemas_schema615_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                componentsschemas_schema615_type_2 = SseTransportConfigOutput.from_dict(data)

                return componentsschemas_schema615_type_2
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                componentsschemas_schema615_type_3 = Schema648.from_dict(data)

                return componentsschemas_schema615_type_3
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                componentsschemas_schema615_type_4 = HostedTransportConfigOutput.from_dict(data)

                return componentsschemas_schema615_type_4
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                componentsschemas_schema615_type_5 = OpenApiTransportConfigOutput.from_dict(data)

                return componentsschemas_schema615_type_5
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            if not isinstance(data, dict):
                raise TypeError()
            componentsschemas_schema615_type_6 = EmailTransportConfigOutput.from_dict(data)

            return componentsschemas_schema615_type_6

        transport_config = _parse_transport_config(d.pop("transportConfig"))

        def _parse_oauth_client_configuration(data: object) -> None | ServerOAuthClientConfiguration:
            if data is None:
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                componentsschemas_schema701_type_1 = ServerOAuthClientConfiguration.from_dict(data)

                return componentsschemas_schema701_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | ServerOAuthClientConfiguration, data)

        oauth_client_configuration = _parse_oauth_client_configuration(d.pop("oauthClientConfiguration"))

        def _parse_oauth_metadata(data: object) -> None | ServerOAuthMetadata:
            if data is None:
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                componentsschemas_schema717_type_1 = ServerOAuthMetadata.from_dict(data)

                return componentsschemas_schema717_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | ServerOAuthMetadata, data)

        oauth_metadata = _parse_oauth_metadata(d.pop("oauthMetadata"))

        visibility = Schema741(d.pop("visibility"))

        is_enabled = d.pop("isEnabled")

        def _parse_last_tool_refresh_at(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        last_tool_refresh_at = _parse_last_tool_refresh_at(d.pop("lastToolRefreshAt"))

        mcp_protocol_version = d.pop("mcpProtocolVersion")

        def _parse_mcp_protocol_detected_at(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        mcp_protocol_detected_at = _parse_mcp_protocol_detected_at(d.pop("mcpProtocolDetectedAt"))

        def _parse_mcp_capabilities(data: object) -> None | Schema749:
            if data is None:
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                componentsschemas_schema748_type_0 = Schema749.from_dict(data)

                return componentsschemas_schema748_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | Schema749, data)

        mcp_capabilities = _parse_mcp_capabilities(d.pop("mcpCapabilities"))

        timeout_protocol = d.pop("timeoutProtocol")

        timeout_total = d.pop("timeoutTotal")

        reset_timeout_on_progress_notification = d.pop("resetTimeoutOnProgressNotification")

        is_output_compression_enabled = d.pop("isOutputCompressionEnabled")

        is_output_compression_transform_enabled = d.pop("isOutputCompressionTransformEnabled")

        output_compression_threshold_bytes = d.pop("outputCompressionThresholdBytes")

        is_skill_serving_enabled = d.pop("isSkillServingEnabled")

        is_app_serving_enabled = d.pop("isAppServingEnabled")

        code_mode_listed_tools = Schema758(d.pop("codeModeListedTools"))

        firewall_rules = []
        _firewall_rules = d.pop("firewallRules")
        for componentsschemas_schema759_item_data in _firewall_rules:
            componentsschemas_schema759_item = Schema760.from_dict(componentsschemas_schema759_item_data)

            firewall_rules.append(componentsschemas_schema759_item)

        protections = Schema764.from_dict(d.pop("protections"))

        created_at = d.pop("createdAt")

        updated_at = d.pop("updatedAt")

        resolved_protections = Schema776.from_dict(d.pop("resolvedProtections"))

        def _parse_server_info(data: object) -> None | ServerInfo:
            if data is None:
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                componentsschemas_schema784_type_0 = ServerInfo.from_dict(data)

                return componentsschemas_schema784_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | ServerInfo, data)

        server_info = _parse_server_info(d.pop("serverInfo"))

        has_apps = d.pop("hasApps")

        has_skills = d.pop("hasSkills")

        server_dto = cls(
            id=id,
            slug=slug,
            tenant_id=tenant_id,
            description=description,
            authorization=authorization,
            transport_config=transport_config,
            oauth_client_configuration=oauth_client_configuration,
            oauth_metadata=oauth_metadata,
            visibility=visibility,
            is_enabled=is_enabled,
            last_tool_refresh_at=last_tool_refresh_at,
            mcp_protocol_version=mcp_protocol_version,
            mcp_protocol_detected_at=mcp_protocol_detected_at,
            mcp_capabilities=mcp_capabilities,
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
            created_at=created_at,
            updated_at=updated_at,
            resolved_protections=resolved_protections,
            server_info=server_info,
            has_apps=has_apps,
            has_skills=has_skills,
        )

        return server_dto
