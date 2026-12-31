# Credentials in Gatana

Use this file to set up credentials, to explain where a credential comes from, or to fix a credential error.

Docs: [Credentials](https://docs.gatana.ai/credentials/), [Profiles: credentials resolution](https://docs.gatana.ai/profiles/#credentials-resolution), [Secret stores](https://docs.gatana.ai/secret-stores/).

## Contents

- [Two parts: configuration and credential](#two-parts-configuration-and-credential)
- [Scopes](#scopes)
- [How Gatana finds the credential for a call](#how-gatana-finds-the-credential-for-a-call)
- [What reaches the server, per transport](#what-reaches-the-server-per-transport)
- [Give a credential](#give-a-credential)
- [OAuth setup](#oauth-setup)
- [Methods that use the caller's token](#methods-that-use-the-callers-token)
- [The need-credentials result](#the-need-credentials-result)
- [Copy, read and delete credentials](#copy-read-and-delete-credentials)
- [Secret stores](#secret-stores)
- [Dashboard steps](#dashboard-steps)

## Two parts: configuration and credential

Gatana keeps two separate things for each server:

1. **The authorization configuration**, in `server.authorization`. It says what kind of secret the server needs and who owns it:

   ```typescript
   authorization: {
     method: 'apikey',                 // 'none' | 'apikey' | 'oauth' | 'oauth-client-credentials'
     apikeys: ['API_KEY'],             // names only, for 'apikey'
     credentialsScope: 'user',         // 'server' | 'user'
     toolRefreshCredentialPolicy: 'any', // 'server-scoped' | 'any' | 'skip'
   }
   ```

2. **The credentials**: the stored values. There can be one server credential, one per user, and one per profile. The client and the model never see them. Gatana puts them into the request when it calls the server.

Use a credential in the server configuration with an expression:

- An API key: `{{ credentials.keys.API_KEY }}` in `url`, `headers`, `env` or `command`.
- An OAuth token: write nothing. Gatana sends `Authorization: Bearer <token>`. Do not set an `Authorization` header yourself for an OAuth server.

## Scopes

| Scope     | Who uses it                                     | Typical use                                                       |
| --------- | ----------------------------------------------- | ----------------------------------------------------------------- |
| `server`  | Everybody who can call the server               | A service account, a team API key, a read-only database user.     |
| `user`    | One person. Each person has their own.          | Mail, calendar, GitHub: each person acts as themselves.           |
| `profile` | Everybody whose session has that profile active | One credential for a team, a project, an agent or one MCP client. |

`credentialsScope` on the server is `server` or `user`. It is the base scope. A profile credential is an override on top of it, and it is optional.

To give a different credential to each MCP client (for example one for Claude Code and one for a CI agent), use a profile for each client. Attach the profile to the client's personal access token or connected OAuth client.

## How Gatana finds the credential for a call

1. If the method is `none`, Gatana uses no credential.
2. **Profile override.** Gatana checks the active profiles in priority order. It uses the first credential for this server that matches `authorization.method`. An API key credential must also have the same number of keys as `authorization.apikeys`. Gatana skips invalid credentials without an error.
3. **Base scope.** If no profile credential applies:
   - `credentialsScope: 'server'`: the server credential. If there is none, the call fails.
   - `credentialsScope: 'user'`: the calling user's credential. If there is none, the call fails with `need-credentials`.

There is **no fallback** between the base scopes. A user-scoped server never uses a server credential, and a server-scoped server never uses a user credential.

Profile priority, highest first:

1. Profiles assigned to the user in locked mode.
2. Profiles assigned to one of the user's teams in locked mode.
3. Profiles assigned to the user.
4. Profiles assigned to one of the user's teams.
5. All other active profiles: URL parameter `?p=`, header `x-gatana-profile-id`, claim mapping, personal access token, connected client.

Inside one level, Gatana sorts by profile name. Only organization owners can lock an assignment.

Tool refresh is different. To read the tool list, Gatana uses `toolRefreshCredentialPolicy`:

- `server-scoped`: the server credential. Refresh fails if there is none. This is the default when you give `authorization` without the field.
- `any`: Use stored server, user, or profile credentials that match the authorization method. Gatana starts with the most recently authorized credential and tries up to five. It tries the next credential if the credential fails, for example if the server rejects it or its token expires and cannot be renewed. A network error or rejection of the server's OAuth client stops the refresh.
- `skip`: no credential.

## What reaches the server, per transport

| Transport                         | API key                                                                                     | OAuth token                                        | Per-user credential possible       |
| --------------------------------- | ------------------------------------------------------------------------------------------- | -------------------------------------------------- | ---------------------------------- |
| `httpstreaming`, `sse`            | Expressions in `url` and `headers`, filled for each call                                    | `Authorization` header for each call               | Yes                                |
| `openapi`                         | Expressions in `headers`, filled for each call                                              | `Authorization` header, if none is set             | Yes                                |
| `hosted`                          | The function's `credentials.apikeys`, for each call. `env` gets the server credential only. | `credentials.headers.authorization`, for each call | Yes, through the function argument |
| `stdio` with an HTTP `transport`  | `env` and `command` get the server credential only, at start                                | `Authorization` header for each call               | OAuth only                         |
| `stdio` with `transport: 'stdio'` | `env` and `command` get the server credential only, at start                                | Not supported                                      | No                                 |

Gatana restarts a `stdio` or `hosted` server when you set or change its credentials.

## Give a credential

Prefer the authorize link. The user types the secret into Gatana, and the secret never passes through the chat.

```typescript
const { url } = await codemode.gatanaApi.getMcpServerCredentialsAuthorizeUrl({
  serverSlug: 'acme',
  scope: 'server', // 'server' | 'user' | 'profile'
  // profileId: 'prfl_...',   // for scope 'profile'
  returnTo: 'thank-you-page',
});
```

- For `apikey`, the page asks for the key values. For `oauth`, it starts the provider's sign-in. For `oauth-client-credentials`, it asks for the client ID and secret.
- The link opens without a Gatana sign-in. API key and OAuth authorization-code links expire after 24 hours. Each lets the user save the credential once. OAuth device-code and client-credentials links from Gatana expire after one hour.
- To get a shared link, you need permission to manage the credential. A server maintainer or admin can get a server link. A profile maintainer or organization owner can get a profile link.
- CLI: `gatana create creds <slug> --scope user|server` prints the link for OAuth.

If the user gives you the value, set it directly. The `type` must match `authorization.method`:

```typescript
// Server scope
await codemode.gatanaApi.updateMcpServerCredentialsServer({
  serverSlug: 'acme',
  body: { type: 'apikey', apikeys: [['ACME_API_KEY', '<value>']] },
});
// The current user's own credential
await codemode.gatanaApi.updateMcpServerCredentialsUser({ serverSlug: 'acme', body: { ... } });
// A profile's credential
await codemode.gatanaApi.updateMcpServerCredentialsProfile({ serverSlug: 'acme', profileId: 'prfl_...', body: { ... } });
```

- `apikeys` here is an array of `[name, value]` pairs. The names must match `authorization.apikeys`.
- OAuth: `{ type: 'oauth', tokenSet: { accessToken, refreshToken?, accessTokenExpiresAt?, idToken? } }`. `accessTokenExpiresAt` is a Unix time in milliseconds. Use this only to import tokens. Normally the user signs in through the link.
- Client credentials: `{ type: 'oauth-client-credentials', clientConfig: { clientId, clientSecret, clientAuthMethod, scopes? } }`.
- CLI: `gatana create creds <slug> -f keys.json --scope server|user`, with `[["ACME_API_KEY","<value>"]]` in the file. The CLI has no profile scope.

Do not write a key value again in your answers. Do not print the values that a read operation returns.

## OAuth setup

An `oauth` server needs two things before anybody can sign in:

1. **OAuth metadata** (`oauthMetadata`). Call `discoverMcpServerOauth({ serverSlug })` for a remote server, or pass `url` for a known issuer or MCP URL. The response is `{ oauthMetadata }`. If the value is `null`, check the vendor's documentation or ask the user for the issuer URL. Save the metadata with `patchServerV2({ slug, body: { oauthMetadata } })`.
2. **An OAuth client** (`oauthClientConfiguration`). Use `gatana create server remote <url> --slug <slug>` for a new server. The CLI can get a client if the provider supports dynamic registration or client ID metadata documents. For an existing server, look for **Auto** next to the client ID under **Settings** in the dashboard.
   - If automatic setup is unavailable, the user registers an app with the provider. Use the **Redirect URI** on the server's **Settings** tab. Save the configuration with `patchServerV2({ slug, body: { oauthClientConfiguration } })`. Set `grantType` to `authorization_code`. Use the client ID, any required secret, and the `clientAuthMethod` and `scopes` from the provider.
   - A client ID or secret can be a secret reference, for example `{{ secrets.vault.google_client_secret }}`.

Notes:

- For well-known services, **Add Server > Popular servers** in the dashboard does both steps.
- Use the `authorization_code` grant. The `device_code` grant exists, but some providers (for example Google) give fewer permissions with it.
- Some providers (for example Atlassian) return ID tokens with a different issuer than the metadata. Gatana refuses these tokens by default. An organization owner can turn on **Settings > Allow different OAuth issuer paths**.
- `oauth-client-credentials` needs only the metadata on the server. Each credential holds its own client ID and secret.

After setup, follow **Give a credential** to get an authorization link for the correct scope.

## Methods that use the caller's token

`token-forward` and `token-exchange` use an access token from the organization's OIDC identity provider.

- **From the request.** A client connects to Gatana with an identity provider access token. Turn on **OIDC Access Token Trust** in the organization settings to accept it.
- **From the last OIDC sign-in.** If the request supplies no suitable token, Gatana uses the stored access token. This can happen with a Gatana sign-in, a personal access token, a Gatana OAuth token, or a Code Mode call. See [Stored identity provider tokens](#stored-identity-provider-tokens).

- With `token-forward`, Gatana sends the token to the server unchanged.
- With `token-exchange`, Gatana exchanges the token at a token endpoint (RFC 8693) and sends the new token to the server.

Set the method in `authorization`. Both methods work with these server types.

- Remote MCP (`httpstreaming` or `sse`).
- OpenAPI (`openapi`).
- Runnable Code (`hosted`).
- Executable App (`stdio`) with `transport` set to `sse` or `httpstreaming`.

```typescript
authorization: {
  method: 'token-forward',
  credentialsScope: 'user',
  // Optional. 'any' or 'skip'. See "Tool refresh" below.
  toolRefreshCredentialPolicy: 'any',
}
```

Gatana uses the MCP server URL or the OpenAPI base URL for requests that carry the token.

By default, Gatana uses the base URL from the OpenAPI specification. It resolves relative server URLs against the specification URL. If a remote specification has no usable server URL, Gatana uses the file's directory. An update to a remote specification file can change the base URL. Set `baseUrl` (Base URL Override) to keep it fixed.

Gatana sends the token in the `Authorization` header when it calls an Executable App or hosted server. Hosted code reads it from `credentials.headers.authorization`.

For `token-exchange`, set these fields too.

- Set `oauthMetadata.as.tokenEndpoint` to the URL that exchanges the token.
- In `oauthClientConfiguration`, set `clientId`, `clientSecret` and `clientAuthMethod`. Set `scopes` if needed.
  Gatana omits `openid` because it only needs the access token.
  The API requires `grantType: 'authorization_code'`. Token exchange ignores this value.
- If the token endpoint requires `audience`, `resource`, or both, set those fields in `authorization.tokenExchange`.

For a JWT in the request, `aud` must include Gatana's client ID, and `exp` must give the expiry time. For an opaque token, the provider's introspection response must show `active: true` and include Gatana's client ID in `aud`.

If Gatana has no token for the caller, it returns `need-idp-token` without an `authorizeUrl`. Give the user the message.

| Caller                                                   | Message                                                                      |
| -------------------------------------------------------- | ---------------------------------------------------------------------------- |
| A user without a stored token                            | An OIDC sign-in link and the requirements for a token sent with the request. |
| A user with an expired access token and no refresh token | An OIDC sign-in link.                                                        |
| A user of an organization without OIDC single sign-on    | Ask an organization owner to set up OIDC single sign-on.                     |
| A service account                                        | Send an identity provider token in the request.                              |

### Tool refresh

For these methods, set `toolRefreshCredentialPolicy` to `any` or `skip`. The API refuses `server-scoped`. If you omit the policy when you set or change the method, Gatana uses the default below. This includes `PATCH` requests that change the method.

- **`any`** uses the caller's token from the request or the stored OIDC sign-in. Scheduled refreshes skip the server. This is the default for remote MCP servers and Executable Apps.
- **`skip`** sends no identity provider token. Scheduled refreshes run. This is the default for OpenAPI and hosted servers because they can list tools without an identity provider token.

To refresh tools from the dashboard, through `POST /api/v1/tools/refresh` or with `gatana tools refresh`, the caller needs read access to the server. The `refresh_tool_cache` tool requires permission to update the server. With `any`, the refresh fails if Gatana has no identity provider token for the caller. The error starts with `Cannot refresh tools: no credential found` and explains how to provide a token.

A refresh replaces the shared tool list with the list from the server. Gatana deletes missing tools and their settings. A refresh with your token uses the list for your account. With `skip`, Gatana replaces stored tools, skills and app pages with the results the server returns without an identity provider token. This can remove tools that the server lists only with a token.

If a remote MCP server, an Executable App or a hosted server returns HTTP 401 during a refresh with a token, Gatana tells the caller that the server rejected the token. If token exchange fails, Gatana gives the caller the error from the token endpoint. Only the caller sees these errors. An OpenAPI refresh reads the specification without sending a token to the API.

### Stored identity provider tokens

While an enabled server uses either method, Gatana encrypts and stores the ID token, access token and refresh token from each OIDC sign-in. Gatana keeps one set per user, replaces it at each sign-in and uses the refresh token to renew an expired access token.

Gatana deletes a user's tokens when you disable or delete the user. If the identity provider rejects a refresh token, Gatana deletes the set that contains it. The user can sign in again to store a new set.

Gatana deletes all stored tokens when no enabled server uses either method. It also deletes them when an owner removes the OIDC settings or changes the issuer, client ID or token endpoint. Gatana needs the organization's OIDC settings to use a stored token.

The audit log records when Gatana stores tokens at sign-in or deletes them under `user_idp_tokens`. It omits renewals and token values.

With `token-forward`, the server receives the access token that the identity provider issued to Gatana at sign-in. The server must accept tokens with the audience of that access token.

Without a refresh token, the user must sign in again when the access token expires. Use the organization's OIDC settings to request refresh tokens.

| Identity provider  | Setting                                                                                                |
| ------------------ | ------------------------------------------------------------------------------------------------------ |
| Okta               | Add `offline_access` to **Scopes**. In Okta, enable the **Refresh Token** grant for the app.           |
| Microsoft Entra ID | Add `offline_access` to **Scopes**.                                                                    |
| Google             | Add `access_type=offline&prompt=consent` to **Authorize Endpoint Extra Parameters**.                   |
| Keycloak           | Add `offline_access` to **Scopes** to get a token that Gatana can use after the Keycloak session ends. |

With either method, Gatana uses a saved server-scoped API key to fill `{{ credentials.keys.X }}` in the environment variables and command of a hosted server or an Executable App. Save the key before you switch to either method. Gatana ignores other stored credentials and rejects new keys while either method is active.

## The need-credentials result

When a call needs a credential that does not exist, the tool result looks like this:

```json
{
  "errorCode": "need-credentials",
  "authorizeUrl": "https://gatana.ai/api/v1/mcp-servers/oauth/gt_.../begin",
  "message": "This tool requires secondary authorization. ..."
}
```

What to do:

1. Give the `authorizeUrl` to the user as a link. Say what it is for: "Sign in to Linear for Gatana."
2. Wait until the user says that it is done. Then call the tool again.

Gatana sends the same result when the provider rejects a stored login, for example a revoked or expired refresh token. The message says the provider rejected the login. For a shared login (server or profile scope), everybody who uses it acts as the account that signs in. Tell the user this before they sign in.

If the missing credential is a server credential and the user cannot manage it, Gatana gives no link. The message says to contact the Gatana administrator. When Gatana knows who authorized a rejected shared login, the message names that person.

## Copy, read and delete credentials

- Copy to another scope: `copyMcpServerCredentials({ serverSlug, id, to: 'profile', profileId })`. Also `to: 'server'`, or `to: 'user'` with an optional `userId`. Use it to turn one person's login into a team credential on a profile.
- List without secrets: `listCredentialsV2({ serverId? })`, `getMcpServerCredentialsServer({ serverSlug })`, `getMcpServerCredentialsUser({ serverSlug })`, `getMcpServerCredentialsProfile({ serverSlug, profileId })`.
- Reveal secrets: `getCredentialSecretV2({ id })` and the `...Apikeys` operations. Do not call these unless the user asks, and do not print the values.
- Delete: `deleteCredentialV2({ id })`, or `deleteMcpServerCredentialsServer`, `...User`, `...Profile`.
- Each credential has its own audit trail: `listCredentialAuditLogsV2({ credentialId })`.

## Secret stores

An organization can connect external secret stores (for example AWS Secrets Manager). A server configuration can then hold a reference instead of a value: `{{ secrets.<store>.<name> }}`. Gatana reads the value at call time. Use this for values that every user shares and that are managed somewhere else. Credentials stay the right place for per-user and per-profile secrets.

## Dashboard steps

- **Server credential and own credential.** Open **Credentials** on the server page. Server maintainers and admins can set the shared credential. Each user can set their own.
- **Method and scope:** server page > **Settings**, authorization section.
- **Profile credential:** **Profiles** > the profile > **Edit** on the server row.
