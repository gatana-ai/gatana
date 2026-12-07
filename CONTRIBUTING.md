# Contributing

Fork the repository, make your changes on a branch, and open a pull request. Use the package guide
to find the checks for your changes.

## Development

Run [`just`](https://github.com/casey/just) from the repository root to list the available commands.
See the linked package guides for development setup.

| Package                                                                                                                                | Common commands                 |
| -------------------------------------------------------------------------------------------------------------------------------------- | ------------------------------- |
| [CLI](packages/gatana-cli/README.md#development)                                                                                       | `just rs-build`, `just rs-test` |
| [JavaScript and TypeScript SDK](packages/gatana-js/README.md#development)                                                              | `just build`, `just generate`   |
| [Python client](packages/gatana-python/README.md#development) and [LangChain backend](packages/gatana-langchain/README.md#development) | `just py-init`, `just py-test`  |

## Releasing

From the repository root, run `just release` to release packages with changes since their last
release tag. The script asks for a version bump for each package and shows a summary before it
starts. After a failure, run the command again to pick up the packages that still need a release.

| Command                  | Use it to                                         |
| ------------------------ | ------------------------------------------------- |
| `just release --dry-run` | Review the release summary                        |
| `just release-force`     | Include packages without changes in the selection |

| Package                       | Published to          | Release tag                   |
| ----------------------------- | --------------------- | ----------------------------- |
| CLI                           | GitHub, npm, Homebrew | `gatana@<version>`            |
| JavaScript and TypeScript SDK | GitHub, npm           | `gatana-sdk@<version>`        |
| Python client                 | GitHub, PyPI          | `gatana-client/v<version>`    |
| LangChain backend             | GitHub, PyPI          | `gatana-langchain/v<version>` |

Reserve GitHub's **Latest** release for stable CLI versions. The shell installer downloads from that
release.

### Automatic releases of the generated clients

The [SDK regeneration workflow](.github/workflows/sdk-regen.yml) checks the Gatana Cloud API every
30 minutes. It updates `gatana-sdk` and `gatana-client` when their generated code changes. A new API
operation gives a minor release. Other changes give a patch release.

If the new client removes a name that users can import, the workflow stops and opens an issue. Use
`just release` for the major release. If publishing fails after the workflow creates a release
commit, a later run can finish that release.

Pull the latest changes before committing. The workflow can update `main` when it publishes. To
preview the workflow locally, run `scripts/sdk-regen.sh --dry-run`. The script leaves the
regenerated files in your working tree.

## License

[MIT License](LICENSE).
