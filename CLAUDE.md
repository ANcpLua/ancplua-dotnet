# ANcpLua .NET plugin sources

This repository holds the public source packages under `packages/`. Each package keeps its plugin identity, license, assets and verification commands. The packages retain their own pinned toolchains.

- `packages/ancplua-dotnet`: seven general .NET skills and two Claude agents, with the manifest `.claude-plugin/plugin.json`. The Claude marketplace `ANcpLua/ancplua-anthropic` installs it from this folder, so a move of the folder goes together with a change there.
- `packages/nami/plugins/nami`: two skills, C# unions and fixture scope. As of 2026-12-01 no marketplace lists it.
- `packages/mstest-extensions`: executable MSTest samples and failure probes. Since 2026-12-01 the `mstest` and `mstest-assertions` skills live in `ANcpLua/claude-skills` (plugin `ancplua`); edit them there.

Since 2026-12-01 the repository has no Codex marketplace and no ChatGPT cloud plugins, by the owner's decision; the plugins already on the owner's OpenAI account receive no updates. Edit the owning source, not installed caches. The union skill's canonical source is the `ANcpLua/csharp-union-types` repository; use an explicit `UNION_SOURCE` checkout for export. Run `make check`, `make check-docs` for Markdown changes (with Bun on the Mac: `bunx --bun markdownlint-cli2` and `bun scripts/check_markdown_links.mjs`), and each changed package's documented verification. Root workflows execute the package gates from their own working directories. Read package AGENTS.md files for their narrower instructions.

Preserve unrelated work. Commit and push authorized changes to main.
