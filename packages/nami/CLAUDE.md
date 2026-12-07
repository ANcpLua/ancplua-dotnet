# Nami skill package

This package holds one portable plugin with two skills: C# unions and fixture scope.
As of 2026-12-01 no marketplace lists it.

- Edit skill guidance in `plugins/nami/skills/<name>/SKILL.md` and its own `references/`.
- The union skill is exported from its canonical repository, `ANcpLua/csharp-union-types`, whose checkout `UNION_SOURCE` selects.
  Change the canonical source first, then use `make sync-union`; do not fork it here.
- Fixture examples use the public MSTest lifecycle API. Do not add background
  cleanup, guessed lifetimes, hidden null suppression or extra dependency injection.
- Use `make check` for package structure and links, `make test` for maintenance
  tests, `make verify-fixtures` for the C# example, and `make verify-union` for the
  pinned compiler/runtime probes. Reports stay in temporary directories.
- `make check` verifies exactly two skills, contained paths and the exported
  union fingerprints. Keep the plugin self-contained.
- Installing the plugin or registering it in a marketplace waits for the owner's request.
  `make check` rejects `.claude`, `.claude-plugin` and other manifest overlays in the package.
- Preserve unrelated work and the unified repository's existing remote. `.idea` belongs
  to Rider and must not be rewritten as part of packaging.
