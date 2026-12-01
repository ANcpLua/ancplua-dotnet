# ancplua-dotnet

Source packages and verification for the ANcpLua .NET plugins.

| Plugin | Source | Current package |
| --- | --- | --- |
| `ancplua-dotnet` | [General .NET workflows](packages/ancplua-dotnet/README.md) | 0.7.9; seven skills, two agents |
| `nami` | [Unions and fixtures](packages/nami/README.md) | 0.2.0; two skills |

General build and package work belongs to `ancplua-dotnet`. Nami supplies union and fixture-ownership guidance.

## Install

Claude Code installs `ancplua-dotnet` from the Claude marketplace
[`ANcpLua/ancplua-anthropic`](https://github.com/ANcpLua/ancplua-anthropic), which takes the plugin from
`packages/ancplua-dotnet` of this repository:

```sh
claude plugin marketplace add ANcpLua/ancplua-anthropic
claude plugin install ancplua-dotnet@ancplua-anthropic
```

As of 2026-12-01 no marketplace lists `nami`.

## History

On 2026-12-01 two packages left this repository. The MSTest skills `mstest` and `mstest-assertions` moved to [`ANcpLua/claude-skills`](https://github.com/ANcpLua/claude-skills), where the `ancplua` plugin ships them; [`packages/mstest-extensions`](packages/mstest-extensions/README.md) keeps their executable samples and failure probes. Submission Studio (`prepare-plugin-submission`), a Codex plugin, was removed; git history and the archived `ANcpLua/prepare-plugin-submission` keep its source.

The same day the Codex and ChatGPT side ended, by the owner's decision: Codex and ChatGPT are no longer in use. The Codex marketplace `.agents/plugins/marketplace.json`, the ChatGPT cloud-plugin tooling (`cloud/`, `scripts/cloud_plugins.py`, `docs/cloud-plugins.md`), the Codex manifest and `agents/openai.yaml` files of `ancplua-dotnet`, and Nami's native Codex messaging skill are removed. Releases already uploaded to the owner's OpenAI account stay there and receive no further updates. Git history keeps the removed files.

## Verify and maintain

```sh
make check
npm ci --ignore-scripts
make check-docs
make verify-nami
make verify-mstest
```

[Skill and documentation validation](docs/skill-validation.md) records the linter,
link checks and the limits of the upstream skill-validator experiment.

Each package retains its original tests, compiler pins and helpers. Root GitHub workflows run those checks with the appropriate package working directory. Package licenses remain in their respective directories.

The C# union skill is an export of its canonical repository, `ANcpLua/csharp-union-types`. To compare or refresh it, use `make -C packages/nami check-union-sync UNION_SOURCE=/absolute/path/to/csharp-union-types` (a checkout of that repository) or the corresponding `sync-union` target.

## Migration

The [migration record](migration/README.md) and [source inventory](migration/source-inventory.json) record original commits, tracked-file hashes and the pre-existing user deletion omitted from the Nami package. The inventory is an import receipt and lists files that later changes removed.
