# ancplua-dotnet

One repository for the ANcpLua .NET plugin marketplace, source packages and verification. The catalog is `.agents/plugins/marketplace.json`.

| Plugin | Source | Current package |
| --- | --- | --- |
| `ancplua-dotnet` | [General .NET workflows](packages/ancplua-dotnet/README.md) | 0.7.8; seven skills |
| `nami` | [Unions, fixtures and Codex messaging](packages/nami/README.md) | 0.1.5; three skills |

The public plugins keep their existing names and responsibilities. Nami supplies union, fixture-ownership and Codex messaging guidance. General build/package work belongs to `ancplua-dotnet`.

On 2026-12-01 two packages left this marketplace. The MSTest skills `mstest` and `mstest-assertions` moved to [`ANcpLua/claude-skills`](https://github.com/ANcpLua/claude-skills), where the `ancplua` plugin ships them; [`packages/mstest-extensions`](packages/mstest-extensions/README.md) keeps their executable samples and failure probes. Submission Studio (`prepare-plugin-submission`), a Codex plugin, was removed; git history and the archived `ANcpLua/prepare-plugin-submission` keep its source.

## Install

For the maintainer account, use the two [fixed cloud plugins](docs/cloud-plugins.md) in both ChatGPT web and Codex desktop. Their archives are generated from this repository; the duplicate Git installations have been removed. Updates replace releases on the same cloud IDs. A Git push alone does not upload a personal cloud release.

Other users can install the public Git marketplace in Codex:

```sh
codex plugin marketplace add ANcpLua/ancplua-dotnet
codex plugin add ancplua-dotnet@ancplua-dotnet
codex plugin add nami@ancplua-dotnet
```

These commands change installation and are separate from source verification. Choose one distribution per plugin: installing both Git and cloud creates two identities. Source migration does not automatically remove an installed plugin.

The [migration record](migration/README.md) records provenance and version alignment.

## Verify and maintain

```sh
make check
npm ci --ignore-scripts
make check-docs
make check-cloud
make verify-nami
make verify-mstest
```

[Skill and documentation validation](docs/skill-validation.md) records the linter,
link checks and the limits of the upstream skill-validator experiment.

Each package retains its original tests, compiler pins and helpers. Root GitHub workflows run those checks with the appropriate package working directory. Package licenses remain in their respective directories.

For local development, `scripts/local_marketplace.py` accepts explicit `--source NAME=PATH` values for every catalog entry and produces an ignored `.local/marketplace` view. It links sources without copying them. Do not edit installed caches.

The C# union skill is an export of its canonical repository, `ANcpLua/csharp-union-types`. To compare or refresh it, use `make -C packages/nami check-union-sync UNION_SOURCE=/absolute/path/to/csharp-union-types` (a checkout of that repository) or the corresponding `sync-union` target.

## Migration

The [source inventory](migration/source-inventory.json) records original commits, tracked-file hashes and the pre-existing user deletion omitted from the Nami package. The original source repositories are archived only after this tree and its consumers have been verified.
