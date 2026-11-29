from http import HTTPStatus
from typing import Any

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.list_mcp_servers_response_200_type_0 import ListMcpServersResponse200Type0
from ...models.list_mcp_servers_response_200_type_1 import ListMcpServersResponse200Type1
from ...models.schema_43 import Schema43
from ...types import UNSET, Response, Unset


def _get_kwargs(
    *,
    format_: Schema43 | Unset = UNSET,
) -> dict[str, Any]:

    params: dict[str, Any] = {}

    json_format_: str | Unset = UNSET
    if not isinstance(format_, Unset):
        json_format_ = format_.value

    params["format"] = json_format_

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/mcp-servers",
        "params": params,
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> ListMcpServersResponse200Type0 | ListMcpServersResponse200Type1 | None:
    if response.status_code == 200:

        def _parse_response_200(data: object) -> ListMcpServersResponse200Type0 | ListMcpServersResponse200Type1:
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                response_200_type_0 = ListMcpServersResponse200Type0.from_dict(data)

                return response_200_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            if not isinstance(data, dict):
                raise TypeError()
            response_200_type_1 = ListMcpServersResponse200Type1.from_dict(data)

            return response_200_type_1

        response_200 = _parse_response_200(response.json())

        return response_200

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Response[ListMcpServersResponse200Type0 | ListMcpServersResponse200Type1]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient | Client,
    format_: Schema43 | Unset = UNSET,
) -> Response[ListMcpServersResponse200Type0 | ListMcpServersResponse200Type1]:
    """List all MCP servers the caller has access to

    Args:
        format_ (Schema43 | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ListMcpServersResponse200Type0 | ListMcpServersResponse200Type1]
    """

    kwargs = _get_kwargs(
        format_=format_,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    *,
    client: AuthenticatedClient | Client,
    format_: Schema43 | Unset = UNSET,
) -> ListMcpServersResponse200Type0 | ListMcpServersResponse200Type1 | None:
    """List all MCP servers the caller has access to

    Args:
        format_ (Schema43 | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ListMcpServersResponse200Type0 | ListMcpServersResponse200Type1
    """

    return sync_detailed(
        client=client,
        format_=format_,
    ).parsed


async def asyncio_detailed(
    *,
    client: AuthenticatedClient | Client,
    format_: Schema43 | Unset = UNSET,
) -> Response[ListMcpServersResponse200Type0 | ListMcpServersResponse200Type1]:
    """List all MCP servers the caller has access to

    Args:
        format_ (Schema43 | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ListMcpServersResponse200Type0 | ListMcpServersResponse200Type1]
    """

    kwargs = _get_kwargs(
        format_=format_,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    *,
    client: AuthenticatedClient | Client,
    format_: Schema43 | Unset = UNSET,
) -> ListMcpServersResponse200Type0 | ListMcpServersResponse200Type1 | None:
    """List all MCP servers the caller has access to

    Args:
        format_ (Schema43 | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ListMcpServersResponse200Type0 | ListMcpServersResponse200Type1
    """

    return (
        await asyncio_detailed(
            client=client,
            format_=format_,
        )
    ).parsed
