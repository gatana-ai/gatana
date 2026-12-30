from http import HTTPStatus
from typing import Any
from urllib.parse import quote

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.check_email_domain_response import CheckEmailDomainResponse
from ...types import Response


def _get_kwargs(
    email_domain_id: str,
) -> dict[str, Any]:

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/email-domains/{email_domain_id}/check".format(
            email_domain_id=quote(str(email_domain_id), safe=""),
        ),
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> CheckEmailDomainResponse | None:
    if response.status_code == 200:
        response_200 = CheckEmailDomainResponse.from_dict(response.json())

        return response_200

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Response[CheckEmailDomainResponse]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    email_domain_id: str,
    *,
    client: AuthenticatedClient | Client,
) -> Response[CheckEmailDomainResponse]:
    """Verify a pending email domain if its DNS TXT record matches the expected value

    Args:
        email_domain_id (str): ID of the email domain

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[CheckEmailDomainResponse]
    """

    kwargs = _get_kwargs(
        email_domain_id=email_domain_id,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    email_domain_id: str,
    *,
    client: AuthenticatedClient | Client,
) -> CheckEmailDomainResponse | None:
    """Verify a pending email domain if its DNS TXT record matches the expected value

    Args:
        email_domain_id (str): ID of the email domain

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        CheckEmailDomainResponse
    """

    return sync_detailed(
        email_domain_id=email_domain_id,
        client=client,
    ).parsed


async def asyncio_detailed(
    email_domain_id: str,
    *,
    client: AuthenticatedClient | Client,
) -> Response[CheckEmailDomainResponse]:
    """Verify a pending email domain if its DNS TXT record matches the expected value

    Args:
        email_domain_id (str): ID of the email domain

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[CheckEmailDomainResponse]
    """

    kwargs = _get_kwargs(
        email_domain_id=email_domain_id,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    email_domain_id: str,
    *,
    client: AuthenticatedClient | Client,
) -> CheckEmailDomainResponse | None:
    """Verify a pending email domain if its DNS TXT record matches the expected value

    Args:
        email_domain_id (str): ID of the email domain

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        CheckEmailDomainResponse
    """

    return (
        await asyncio_detailed(
            email_domain_id=email_domain_id,
            client=client,
        )
    ).parsed
