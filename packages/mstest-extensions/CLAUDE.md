# MSTest extension samples

This package holds MSTest samples and failure probes. The `mstest` and `mstest-assertions` skills that lived
here moved to `ANcpLua/claude-skills` (plugin `ancplua`) on 2026-12-01; edit them there.

The solution includes an intentionally failing probe executable; verify it with
`scripts/verify_mstest_probes.py` or `make verify`, not a whole-solution test run. `make check` validates the
local Markdown links. The examples pin their SDK in `global.json`.
