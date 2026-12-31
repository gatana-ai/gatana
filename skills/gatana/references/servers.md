# Servers in Gatana

Use this file when you add or change a server. The examples use Code Mode. Over plain MCP, call `gatana-api_<operation>` with the same arguments. Over REST, send the `body` value as the JSON request body.

Docs: [Tool servers](https://docs.gatana.ai/tool-servers-fundamentals/), [Adding a server](https://docs.gatana.ai/gateway-introduction/), [Standard MCP](https://docs.gatana.ai/servers-standard-mcp/), [Runnable code](https://docs.gatana.ai/servers-runnable-code/), [OpenAPI](https://docs.gatana.ai/servers-openapi-swagger/), [Persistent storage](https://docs.gatana.ai/persistent-storage/), [Tailscale](https://docs.gatana.ai/tailscale/). Guide: [How to run serverless functions as MCP tools](https://www.gatana.ai/guides/run-serverless-functions-as-mcp-tools).

## Contents

- [The server record](#the-server-record)
- [Remote server: httpstreaming and sse](#remote-server-httpstreaming-and-sse)
- [Executable app: stdio](#executable-app-stdio)
- [Hosted code: hosted](#hosted-code-hosted)
- [OpenAPI specification: openapi](#openapi-specification-openapi)
- [Change a server](#change-a-server)
- [Tools of a server](#tools-of-a-server)
- [Dashboard steps](#dashboard-steps)

## The server record

`createServerV2` needs `slug` and one of these two fields:

- `transportConfig`: the full configuration. Use it when you know the address, the command or the specification.
- `transportConfigType`: only the kind (`httpstreaming`, `sse`, `stdio`, `hosted` or `openapi`). Gatana makes a default configuration. Fill it in later with `patchServerV2`.

Optional fields:

| Field                                       | Default                | Meaning                                                          |
| ------------------------------------------- | ---------------------- | ---------------------------------------------------------------- |
| `description`                               | empty                  | Shown to people and to the model. Say what the server is for.    |
| `visibility`                                | `private`              | `organization` lets every member use the server.                 |
| `isEnabled`                                 | `true`                 | A disabled server keeps its configuration and has no tools.      |
| `authorization`                             | `none`, `server` scope | See [credentials.md](credentials.md).                            |
| `oauthMetadata`, `oauthClientConfiguration` | none                   | Read **OAuth setup** in [credentials.md](credentials.md).        |
| `timeoutProtocol`, `timeoutTotal`           | organization default   | Seconds for one protocol request, and for one tool call.         |
| `resetTimeoutOnProgressNotification`        |                        | A progress notification resets the protocol timeout.             |
| `isOutputCompressionEnabled`                | `true`                 | Large outputs are compressed and indexed.                        |
| `isAppServingEnabled`                       | `true`                 | Clients get the server's MCP Apps. See [MCP Apps](#mcp-apps).    |
| `codeModeListedTools`                       | `all-tools`            | Tools in the Code Mode list of a client with MCP Apps support.   |
| `firewallRules`                             | none                   | `[{ condition: '<CEL>', action: 'deny' \| 'log' \| 'modify' }]`. |

The slug: lowercase letters, digits and hyphens, starts with a letter or digit, 20 characters or fewer, unique in the organization.

## Remote server: httpstreaming and sse

The server runs somewhere else. Gatana connects to its URL.

```typescript
await codemode.gatanaApi.createServerV2({
  body: {
    slug: 'linear',
    description: 'Linear issues and projects',
    transportConfig: { type: 'httpstreaming', url: 'https://mcp.linear.app/mcp' },
    authorization: { method: 'oauth', credentialsScope: 'user', toolRefreshCredentialPolicy: 'any' },
  },
});
```

- `url`: the MCP endpoint. It can hold a credential expression, for example `https://example.com/mcp?key={{ credentials.keys.API_KEY }}`.
- `headers`: `[name, value]` pairs. Values can hold credential expressions and secret references.
- Use `sse` only for a server that still speaks the Server-Sent Events transport.
- An OAuth server needs OAuth metadata and a client before anybody can sign in. Read **OAuth setup** in [credentials.md](credentials.md).

## Executable app: stdio

Use this transport for `npx` and `uvx` servers. Gatana runs the command in a Debian Bookworm container inside an isolated virtual machine (Kata Containers). The organization needs a paid plan and must allow members to add local servers.

```typescript
// "@acme/mcp-server" is a placeholder. Use the package that the vendor documents.
await codemode.gatanaApi.createServerV2({
  body: {
    slug: 'acme',
    description: 'Acme tickets, read and write',
    transportConfig: {
      type: 'stdio',
      command: 'npx -y @acme/mcp-server',
      transport: 'stdio',
      env: [['ACME_API_KEY', '{{ credentials.keys.ACME_API_KEY }}']],
    },
    authorization: {
      method: 'apikey',
      apikeys: ['ACME_API_KEY'],
      credentialsScope: 'server',
      toolRefreshCredentialPolicy: 'server-scoped',
    },
  },
});
```

| Field                 | Meaning                                                                                                                              |
| --------------------- | ------------------------------------------------------------------------------------------------------------------------------------ |
| `command`             | The command line. It can hold `{{ credentials.keys.X }}` and secret references.                                                      |
| `transport`           | What the process speaks: `stdio`, `httpstreaming` or `sse`.                                                                          |
| `httpPort`, `urlPath` | For an HTTP process: the port it listens on, and the path of its MCP endpoint.                                                       |
| `dockerImage`         | A different image to run the command in.                                                                                             |
| `env`                 | `[name, value]` pairs.                                                                                                               |
| `healthCheck`         | `{ enabled, url, delaySeconds, intervalSeconds, failureThreshold }` for an HTTP process.                                             |
| `requests`            | CPU and memory to reserve.                                                                                                           |
| `storage`             | `{ enabled: true }` gives a persistent volume at the path in `GATANA_DATA_DIR`.                                                      |
| `tailscale`           | `{ enabled: true, authKey, hostname? }` lets the process reach hosts on the organization's tailnet. Use a tagged, non-ephemeral key. |

Files: upload service-account files and similar with `createMcpServerFile`, or in the dashboard. They appear in the working folder of the process.

**Credential limit:** `command` and `env` are filled one time, when Gatana starts the process, with the **server-scoped** credential. A user-scoped API key never reaches them. For per-user OAuth, the process must speak HTTP (`transport: 'httpstreaming'` or `'sse'`). Gatana then adds `Authorization: Bearer <token>` to each request. OAuth is not possible for a process with `transport: 'stdio'`.

Gatana deploys the server when you create or change it. Server members can check the deployment status with `getMcpServerRunningStatus({ serverSlug })` or `gatana deploy get <slug>`. With the `maintainer` role or higher, run `gatana deploy logs <slug>` to read container logs. Do not log request headers. They can contain caller credentials.

## Hosted code: hosted

Gatana runs your tool functions in Node.js 24 or Python 3.13. It needs a paid plan.

With the CLI, which is the easiest way:

```bash
gatana faas init my-tools          # makes a Node.js template
gatana faas verify my-tools        # checks the package (needs Node.js)
gatana faas run my-tools add -p a=1 -p b=2
gatana faas upload my-tools-server my-tools --create   # creates the server, deploys, waits
```

`faas init`, `verify` and `run` work with Node.js packages. `faas upload` works with both runtimes. `--create` makes a Node.js server. For Python, create the server first with `transportConfig: { type: 'hosted', runtime: 'python313' }`, then upload.

The package needs one entry file in its root: `index.js` (Node.js) or `main.py` (Python). It exports `schema` and one function per tool:

```javascript
import z from 'zod';

export const schema = {
  add: {
    description: 'Adds two numbers',
    input: z.object({ a: z.number(), b: z.number() }),
  },
};

export function add({ a, b }, credentials) {
  return String(a + b);
}
```

```python
from pydantic import BaseModel

class AddInput(BaseModel):
    a: float
    b: float

schema = {"add": {"description": "Adds two numbers", "input": AddInput}}

def add(args, credentials):
    return str(args["a"] + args["b"])
```

The second argument, `credentials`, holds the credential that Gatana resolved for this call. This is the only server kind where per-user API keys reach your code:

```javascript
{
  headers: { authorization: 'Bearer <token>' }, // for OAuth
  apikeys: [['KEY_NAME', 'value']],            // for API keys
  gatanaUserEmail: 'jane@example.com'           // null when no user called
}
```

- `env` in `transportConfig` sets environment variables. They use the server-scoped credential only.
- Node.js: put `node_modules` in the package. Python: add `requirements.txt` (installed with uv at each start, about one minute at most) or a `vendor` folder.
- The file system resets at each deploy. Turn on `storage` and write to `GATANA_DATA_DIR` to keep files.

A `schema` entry can include MCP tool `annotations`. Gatana sends them in the tool list and uses `readOnlyHint` in its access rules.

```javascript
export const schema = {
  query: {
    description: 'Run a query',
    input: z.object({ q: z.string() }),
    annotations: { readOnlyHint: true },
  },
};
```

With OAuth, your tool sends the access token to the service. If the service rejects the token, throw
`CredentialsRejectedError` to tell Gatana. Gatana retries the tool call once if it gets a fresh token.

```javascript
class CredentialsRejectedError extends Error {}

export async function query({ q }, credentials) {
  const response = await fetch('https://api.example.com/query?q=' + encodeURIComponent(q), {
    headers: { authorization: credentials.headers.authorization },
  });
  if (response.status === 401) {
    throw new CredentialsRejectedError('The service rejected the token');
  }
  return await response.text();
}
```

- Define the error class with the exact name `CredentialsRejectedError`. In Python, inherit from `Exception`.
- Report the rejection before your tool changes data. A retry runs the whole tool again.
- Gatana can also retry when an HTTP library such as Axios, Got, HTTPX, or requests throws an error with status 401. The tool must have `readOnlyHint: true` or `idempotentHint: true`.
- With `fetch`, check `response.status` and throw the error yourself. `fetch` returns a response for HTTP 401.
- If the OAuth provider rejects the refresh token, Gatana asks the caller to authorize the server again. For API keys, Gatana returns your tool's error message.

## OpenAPI specification: openapi

Gatana makes one tool for each operation in the specification. No code runs.

```typescript
await codemode.gatanaApi.createServerV2({
  body: {
    slug: 'petstore',
    transportConfig: {
      type: 'openapi',
      method: 'specUrl',
      specUrl: 'https://petstore3.swagger.io/api/v3/openapi.json',
      baseUrl: '', // empty: use the servers entry of the specification
      headers: [['X-Api-Key', '{{ credentials.keys.PETSTORE_KEY }}']],
    },
    authorization: {
      method: 'apikey',
      apikeys: ['PETSTORE_KEY'],
      credentialsScope: 'user',
      toolRefreshCredentialPolicy: 'skip',
    },
  },
});
```

- `method: 'specUrl'` fetches the specification from `specUrl` and keeps it current. `method: 'spec'` takes the document in `spec` as a string. Use it when the URL is private or to pin a version.
- Test a URL first with `testMcpServerOpenapi`.
- The tool name comes from `operationId`. Without one, Gatana uses `<method>_<path>`.
- Use `toolRefreshCredentialPolicy: 'skip'`: reading the specification needs no credential.
- With OAuth, Gatana adds the bearer token when no `Authorization` header is set.

## Change a server

- `patchServerV2({ slug, body: { ... } })`: send only the fields to change (JSON Merge Patch). `null` clears `oauthMetadata` or `oauthClientConfiguration`.
- `updateServerV2({ slug, body })`: send the full object from `getServerV2`.
- CLI: `gatana patch server <slug> -f patch.json`, or `-p key=value`.
- Turn a server on or off: `patchServerV2({ slug, body: { isEnabled: false } })`.
- Delete: `deleteServerV2({ slug })`. This stops the process and removes the tools from all clients. Confirm with the user first.

## Tools of a server

- `listMcpServerTools({ serverSlug })`: the cached tool list, including disabled tools.
- `updateMcpServerToolIsEnabled({ serverSlug, toolName, body: { value: false } })`: turn off one tool for everybody. The field is `value`, not `isEnabled`.
- `updateMcpServerAllToolsIsEnabled({ serverSlug, body: { value: true } })`: all tools.
- `patchMcpServerTool({ serverSlug, toolName, body })`: change what clients see. Each override has a switch and a value: `overrideToolName` + `toolNameOverride`, `overrideDescription` + `descriptionOverride`, `overrideInputSchema` + `inputSchemaOverride`.
- Refresh with `gatana tools refresh --server <slug>`, the dashboard **Refresh** button on the server page, or `POST /api/v1/tools/refresh?serverSlug=<slug>` with `Accept: text/event-stream`. Scheduled refreshes skip servers that use `token-forward` or `token-exchange` with `toolRefreshCredentialPolicy: 'any'`. See [Tool refresh](credentials.md#tool-refresh).

To limit tools for one group only, use a profile. See [profiles.md](profiles.md#tool-configuration).

## MCP Apps

This feature is in beta. It needs Gatana v1.55.0 or later. Docs: [MCP Apps](https://docs.gatana.ai/mcp-apps/).

An MCP server can attach a web page to a tool (an MCP App). A client that supports the MCP Apps extension shows the page in the chat. Gatana passes these pages to the client when `isAppServingEnabled` is `true`, which is the default. The dashboard also opens them, on the **Apps** tab of the server page.

If the app does not show in the client, check these causes in order:

1. **The client does not support MCP Apps.** The tool still returns its text result.
2. **The session runs in Code Mode and the client did not declare the MCP Apps extension.** The client then lists only `search_tools`, `execute_code` and the promoted tools. For a client that declares the extension, Gatana adds the tools of each server with `isAppServingEnabled: true` and a tool with an app. A new server lists all its tools (`all-tools`). To list only the tools that open an app, and the tools that the app calls, set `patchServerV2({ slug, body: { codeModeListedTools: 'app-tools' } })`. With `no-tools`, Gatana lists no tool of the server, so its apps do not open in Code Mode. If the organization ran Gatana v1.55.5, its servers from that time can still have `app-tools`. An app shows only when the model calls the listed tool directly, not when a script in `execute_code` calls it. Organizations with many tools can be in automatic Code Mode.
3. **`isAppServingEnabled` is `false`** on the server. Set it with `patchServerV2({ slug, body: { isAppServingEnabled: true } })`.
4. **The tool list is old.** Refresh the tools. Gatana reads the app metadata of a tool at refresh.

If the app shows but has no data, output compression replaced a large result with a summary. Set `isOutputCompressionEnabled` to `false` on that server.

A server can mark a tool as app-only. Models do not see such a tool, and Code Mode, the REST API and the CLI do not list it. To let models use it, call `patchMcpServerTool({ serverSlug, toolName, body: { overrideAppOnly: true } })`.

A button in an app calls its tool by the name that the server reports, without the slug prefix. Gatana accepts that name from a client that declared the MCP Apps extension. If two servers have an app tool with the same name, that button does not work. Do not add the same MCP App server two times.

## Dashboard steps

1. Click **Add Server** at the top right.
2. Choose one:
   - **Popular servers**: one click for well-known services. Sets up OAuth when the vendor allows it.
   - **By transport**: remote, executable app, hosted code or OpenAPI.
   - **Search MCP registries**: the official MCP registry and Glama.
   - **Built-in**: tools that Gatana provides.
3. Fill in the configuration and save.
4. On the server page, open **Settings > Authorization** for the method and scope, and **Credentials** for the values.
5. Open **Access** to add members.
