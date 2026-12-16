# Fields and sources of truth

Use the [shared field definitions](https://github.com/Astraive/Glint/blob/main/.github/project-management/project.json) and match the live field names and options before making an authorized project edit. Preserve field and option IDs. Do not create local shadows for existing native fields.

| Field | Source and library use |
| --- | --- |
| Repository, Title, Labels, Assignees | Native issue data. Repository is `Astraive/glint-library`; never infer ownership from Repo role or assign someone without an accepted handoff. |
| Milestone, Parent issue, Sub-issues progress, Updated | Native milestone and relationship data. Reconcile missing native relationships with cited requirements before using progress rollups. |
| Native issue Type | Organization-owned Bug, Feature, or Task when applicable. Do not rename it or use it to store the full work-type taxonomy. |
| Status | Board workflow: Backlog, Ready, In Progress, In Review, Blocked, Done. Verification is a review step, not a separate status. Follow the [issue lifecycle](../issues/issue-lifecycle.md) for each transition. |
| Priority, Size, Work type, Kind, Area | Mirrors of the corresponding repository labels. If an optional mirror is missing or stale, use the issue labels and reconcile the view rather than creating another option. |
| Platform | Multiple applicable targets, or `all` for portable work. Fall back to the full set of platform labels if the field does not support an exact write. Support is verified separately. |
| Repo role, Phase | Optional display context: Theme Library and the applicable L0–L3 phase. Repository and native Milestone take precedence. |
| Blocked | Derived from unresolved hard prerequisites, including dependencies still documented only in the issue body. A blank or stale field is unknown, not No; Status is a separate workflow decision. |
| Effort | Estimated person-days, not observed elapsed time. Leave unset if unestimated; exclude container coordination from child effort sums. |
| Target release | Planning label from [milestone definitions](../planning/milestones.md), not a tag, date, or release approval. |

For a [registry generation](https://github.com/Astraive/glint-library/issues/22) item, its issue supplies Catalog area, P0 priority, M size, Feature work type, Task kind, portable target, and native L1 milestone. The board must not report Ready merely because the mirrors exist. Check the [validator’s](https://github.com/Astraive/glint-library/issues/21) accepted contract and exact receipt first.

Do not populate dates or iterations without an agreed schedule for the work. If a field needs changing, compare the current schema with the shared configuration, document the reason and migration, and verify readback. Do not overwrite existing options to make one library view easier to filter.
