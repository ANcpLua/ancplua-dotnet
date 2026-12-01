# nami

One portable plugin with two skills:

| Skill | Purpose |
| --- | --- |
| [C# unions](plugins/nami/skills/csharp-union-types/SKILL.md) | C# 15 unions, closed hierarchies, matching and serialization |
| [Fixture scope](plugins/nami/skills/fixture-scope/SKILL.md) | Explicit ownership, shared inputs and cleanup |

Version 0.2.0 (2026-12-01) removes the native Codex messaging skill, the OpenAI listing
fields of `plugin.json` and the Codex install line, because Codex and ChatGPT are no longer in use.
Version 0.1.5 exports the union skill for the .NET 11 release (SDK 11.0.100) with
its System.Text.Json union guidance, and the package checks run on that SDK.
Version 0.1.4 clarified the existing fixture and message-delivery workflows as
ordered steps. The fixture declaration is excerpted from the verified example;
its implementation and lifecycle guarantees are unchanged.

As of 2026-12-01 no marketplace lists the package. It keeps the portable `plugin.json`
and `skills/` layout. The C# union skill also ships in the `ancplua` plugin of
[ANcpLua/claude-skills](https://github.com/ANcpLua/claude-skills), which Claude loads.
The checks below do not install or register plugins.

```sh
make check
make test
make verify-fixtures
make verify-union
```

`make check` validates package structure, local links and exported union hashes.
`make verify-fixtures` builds and runs the fixture example in a temporary directory.
`make verify-union` runs the pinned compiler and runtime probes, including replacing
only the library underneath an unchanged consumer. Its temporary reports are deleted
when the command returns.

The union source is the canonical `ANcpLua/csharp-union-types` repository, whose checkout `UNION_SOURCE` selects. Use
`make check-union-sync` to compare it and `make sync-union` to explicitly export it
into this plugin package. It does not create another standalone checkout.
Override `UNION_SOURCE` if the canonical source is elsewhere. Only when deliberately
maintaining another distribution, pass `UNION_CHECKOUT=/absolute/path` to include
that additional export. Plugin use does not need either external checkout.

MSTest API lookup, assertion guidance, the generated API table and their verifiers
are maintained in [mstest-extensions](https://github.com/ANcpLua/ancplua-dotnet/tree/main/packages/mstest-extensions).
