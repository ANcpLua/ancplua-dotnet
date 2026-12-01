# MSTest extension samples

Executable MSTest samples and failure probes on MSTest.Sdk 4.5.3, Microsoft.Testing.Platform 2.5.3,
the AllMicrosoft extensions profile and Microsoft code coverage.

The `mstest` and `mstest-assertions` agent skills that lived in `skills/` moved to
[`ANcpLua/claude-skills`](https://github.com/ANcpLua/claude-skills/tree/main/plugins/ancplua/skills) on
2026-12-01, where the `ancplua` plugin ships them. Changes to the skills go there. The skill folder, the
Codex and ChatGPT plugin manifest, the packaging and install scripts and the model-selection evaluations served
that plugin and were removed with it; git history keeps them. For the public API of an MSTest version, the
skills point to `ref api` and [`ANcpLua/dotnet-api-notes`](https://github.com/ANcpLua/dotnet-api-notes).

## What is here

| Path | Contents |
| --- | --- |
| `examples/MSTestExtensionSamples` | 31 sample test cases: custom data sources, argument display labels, assertion rejection, conditions, execution attributes, diagnostic failures, async suspension and cancellation, per-row resource isolation |
| `examples/MSTestExtensionProbes` | A probe executable that exits 2 on purpose: three failures that keep their messages, one inconclusive result, one skipped body |
| `scripts/verify_versions.py` | Copies the examples into a temporary workspace per exact MSTest.Sdk version and checks discovery, execution and the probes |
| `scripts/verify_mstest_probes.py` | Runs the probes through the real runner and checks each outcome and seven declaration locations in TRX and JSON discovery |

## Verify

```sh
make check    # local Markdown links
make verify   # python3 scripts/verify_versions.py 4.5.3
```

Pass another exact MSTest.Sdk version to `scripts/verify_versions.py` to check it; a version counts as
checked once its run passes. CI runs the 4.5.3 baseline on pushes to `main` and accepts a requested version by
manual dispatch. As of 2026-11-15, 4.5.1 and 4.5.3 each passed 31 examples and 5 runner probes.

The solution includes the probe executable, which fails by design, so a whole-solution `dotnet test` reports
failures. Use the verifiers above for execution. Logs and reports stay in the ignored `artifacts/` folder.

The [changelog](CHANGELOG.md) records the plugin releases up to 4.1.2.
