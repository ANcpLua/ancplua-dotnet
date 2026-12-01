# MSTest companion routing

The `ancplua` plugin from [ANcpLua/claude-skills](https://github.com/ANcpLua/claude-skills)
owns native MSTest/MTP guidance in its `mstest` and `mstest-assertions` skills. Select the
smallest matching installed skill; a host may show the skill name without the plugin prefix. Preserve the caller's
scope: a read-only audit remains read-only after delegation.

| Task | Companion skill |
| --- | --- |
| Test/project edits, lifecycle, solution or CI inclusion | `ancplua:mstest` |
| API availability, version comparisons and built-in behavior | `ancplua:mstest` |
| Precise assertion selection or correction | `ancplua:mstest-assertions` |
| Commands, runner identification, discovery, filtering, TRX, coverage, zero tests | `ancplua:mstest` |
| Reusable data/assertions, execution attributes, policies, fixtures, custom filters | `ancplua:mstest` |
| Practical report-only quality, flakiness and maintainability review | `ancplua:mstest` |
| Assertion-only report | `ancplua:mstest` |
| Formal named test-smell taxonomy | `ancplua:mstest` |
| Hypothetical behavior changes the suite would miss | `ancplua:mstest` |
| Evidence for an identified fix, feature or change | `ancplua:mstest` |
| Native AOT publication, trimming and generated discovery | `ancplua:mstest` |

Keep general MSBuild evaluation/imports, NuGet version chains, analyzer loading
and severities, and release artifact integrity in this plugin. For mixed tasks,
use those skills for their part and the companion for MSTest semantics. Do not
copy test instructions back here or preload all skills for every audit.

If the companion is unavailable, report the missing plugin and name its source,
[ANcpLua/claude-skills](https://github.com/ANcpLua/claude-skills). Do not claim
an unavailable skill was invoked.
