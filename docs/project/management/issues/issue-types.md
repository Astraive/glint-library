# Issue kinds and work types

Choose the issue’s structural **kind** first and its deliverable **work type** second. In the shared project, **Work type** reflects the `type:*` label. GitHub’s native **Type** is organization-owned and coarser; it does not stand in for either dimension. For example, [CAT-001](https://github.com/Astraive/glint-library/issues/19) uses native Feature and `type:feature`; the [L1 gate](https://github.com/Astraive/glint-library/issues/33) uses native Task, `type:test`, and `kind:gate`.

| Kind | Library use |
| --- | --- |
| `roadmap` | The [existing master roadmap](https://github.com/Astraive/glint-library/issues/4) coordinates release gates. Do not open a second master for the same scope. |
| `epic` | A domain container such as [CAT-EPIC](https://github.com/Astraive/glint-library/issues/16). Break it into independent executable children; use `size:XL` for coordination. |
| `task` | An implementation, bug, research, documentation, or maintenance outcome small enough to review and accept on its own. |
| `gate` | A distinct milestone decision and evidence receipt, not a place to implement a missing validator, theme, or rollout. |

Use the existing detailed types:

| Work type | Example decision |
| --- | --- |
| `epic` | Coordinate official starter themes across separate implementation and review tickets. |
| `feature` / `enhancement` | Add deterministic index generation / improve an existing preview flow. |
| `task` / `chore` | Deliver a concrete catalog integration / maintain repository tooling. |
| `bug` | Fix an observed mismatch against a specified registry/schema contract. |
| `documentation` | Publish contributor, license, or release guidance with named scope. |
| `test` | Add a fixture-backed check or make a gate decision against observed evidence. |
| `research` | Decide artifact storage or signing scope using a time-boxed, sourced comparison. Findings do not ship a feature. |
| `security` | Track a public, cleared defensive control. Private reports stay private. |
| `refactor` / `performance` | Preserve behavior in internal restructuring / prove a resource improvement with comparable measurements. |
| `maintenance` / `duplicate` | Perform recurring upkeep / point to the canonical issue and record why this issue is redundant. |

Use [issue labels](issue-labels.md) for exact spellings and make scope distinctions before importing items into the shared project. Do not create new organization issue types to express a library-only category.
