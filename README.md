# Gatana CLI and SDKs

Gatana is a Model Context Protocol (MCP) gateway that manages which tools your AI agents can use.
This repository contains the Gatana CLI and client libraries.

[Website](https://gatana.ai) · [Documentation](https://docs.gatana.ai/) ·
[API reference](https://docs.gatana.ai/public-api-introduction/) ·
[Discord](https://discord.gg/mrEkuSUBvg)

| What you want to do                            | Package guide                                             | Install                             |
| ---------------------------------------------- | --------------------------------------------------------- | ----------------------------------- |
| Gatana CLI (Manage servers, credentials, etc)  | [`gatana`](packages/gatana-cli/README.md)                 | [CLI quick start](#cli-quick-start) |
| Call the API from JavaScript or TypeScript     | [`gatana-sdk`](packages/gatana-js/README.md)              | `npm install gatana-sdk`            |
| Call the API from Python                       | [`gatana-client`](packages/gatana-python/README.md)       | `pip install gatana-client`         |
| Run a LangChain deep agent in a Gatana sandbox | [`gatana-langchain`](packages/gatana-langchain/README.md) | `pip install gatana-langchain`      |

For SDK credentials, see [Configuration](#configuration).

## CLI quick start

Choose one method to install the CLI on macOS or Linux.

**npm**

```bash
npm install -g gatana
```

**Homebrew**

```bash
brew install gatana-ai/tap/gatana
```

**Shell installer**

```bash
curl -fsSL https://github.com/gatana-ai/gatana/releases/latest/download/install.sh | sh
```

If you need to create an organization, run `gatana signup` after you install the CLI.

### Manage Gatana from a terminal

Sign in to your organization in the browser. Then list its MCP servers.

```bash
gatana config login
gatana get servers
```

### Connect an AI agent to Gatana

```bash
gatana install
```

The command signs you in if needed. It sets up the Gatana MCP connection and syncs your
organization's skills for each supported agent it finds. It also adds a hook to keep the skills
current. To set up specific agents, run a command such as `gatana install claude codex`.

Then sign in from each agent. The command prints the steps. See also the
[agent setup steps](packages/gatana-cli/README.md#quick-start).

## Agent skill

The [Gatana skill](skills/gatana/SKILL.md) comes with every Gatana organization. It shows your agent
how to add MCP servers, set up profiles, and work with credentials.

Agents that support [skills over MCP](https://docs.gatana.ai/skills-install/#skills-over-mcp) get
access to the skill automatically when they connect to Gatana. The CLI also copies it to supported
agents when you run `gatana install`.

If your agent needs the skill before it connects to Gatana or lacks support for skills over MCP, use
this command to install a local copy.

```bash
npx skills add gatana-ai/gatana
```

## Configuration

By default, the CLI and SDKs use the first source that supplies both credentials and the address of
your organization.

1. **SDK options.** Pass an API key or personal access token and an organization ID or base URL.
2. **Environment variables.** Set `GATANA_API_KEY` and either `GATANA_ORG_ID` or `GATANA_BASE_URL`.
3. **Saved CLI login.** Run `gatana config login` to save credentials in `~/.gatana.config`. The
   SDKs can read the same file.

### Environment variables

For scripts and CI, set a token and the address of your organization. See
[Clients & API Keys](https://docs.gatana.ai/connected-clients/#personal-access-tokens) for how to
create a personal access token.

| Variable          | Value                                                                                                         |
| ----------------- | ------------------------------------------------------------------------------------------------------------- |
| `GATANA_API_KEY`  | API key or personal access token                                                                              |
| `GATANA_ORG_ID`   | Gatana Cloud organization ID. For `my-org`, the base URL is `https://my-org.gatana.ai`.                       |
| `GATANA_BASE_URL` | Organization base URL, for example `https://gatana.example.com`. This overrides the URL from `GATANA_ORG_ID`. |

### Config file

The CLI saves one entry per organization in `~/.gatana.config` and sets the file permissions to
owner only (mode 600). Use `GATANA_ORG_ID` to select a saved organization or
`gatana config set-default my-org` to change the default.

A browser login saves OpenID Connect (OIDC) tokens. The CLI and JavaScript SDK refresh these tokens
when needed. For a reusable login with the Python client, save a personal access token with
`gatana config login my-org --pat <token>`.

<details>
<summary>Config file fields</summary>

- `orgs` holds the `orgId`, `baseUrl`, and credentials of each saved organization. The `pat` field
  holds a personal access token. The `tokens` object holds `access_token`, `refresh_token`, and
  `expires_at`.
- `clientId` identifies the OAuth client for a login through gatana.ai. An entry without this field
  uses `<org-id>-cli`.
- `defaultOrgId` selects the organization when you leave `GATANA_ORG_ID` unset.
- `apexClients` stores the OAuth client the CLI registered at each sign-in URL. The CLI reuses that
  registration for later logins.

</details>
