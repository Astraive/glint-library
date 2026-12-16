# Read the library through project views

Start with the shared **Library Contributions** view or use the repository filter `repo:Astraive/glint-library is:issue` temporarily. Use dynamic filters on the existing board instead of moving or duplicating items. Exact names and access vary; the [declared views](https://github.com/Astraive/Glint/blob/main/.github/project-management/project.json) do not prove that every setting is saved. Treat the table as a navigation recipe, not a request to recreate the shared board.

| Question | Layout and filter in addition to the library scope | Readout |
| --- | --- | --- |
| What is the overall plan? | **Master Roadmap** board; phases L0–L3 | Compare phase and status; use the [roadmap issue](https://github.com/Astraive/glint-library/issues/4) for scope. |
| What is being implemented now? | Board grouped by Status; `status:"In Progress","In Review"` | Separate implementation and verification; show the owner and linked PR. |
| What is untriaged or unassigned? | **All Backlog Items** table; `status:Backlog`; inspect `no:assignee` separately | Review missing metadata and intake independently of Ready work. |
| How is each workstream doing? | **Epics** table; `label:"kind:epic"` | Show native child progress, then inspect issues whose links have not been reconciled. |
| Which milestone is next? | **Milestone Roadmap** table grouped by native Milestone | Use exit evidence and entry conditions rather than putting undated work on a calendar. |
| What demands early attention? | **P0 Critical Path** table; both `label:"priority:P0"` and `label:"path:critical"`, exclude Done | Verify a derived path has been run. Review other P0 work separately if the path label is empty. |
| What cannot advance? | **Currently Blocked** table with derived Blocked=Yes where available | Check native blockers and **Depends On**. Also surface missing/stale Blocked values during triage. |
| Which signoffs are pending? | **QA and Verification** or **Release Readiness**; `label:"kind:gate" is:open` | Open each gate and check its named evidence and P0 disposition. |
| Which issues belong to a catalog or rights review? | **Library Contributions** table grouped by Area; narrow to Catalog, Official Themes, Licensing, or Community | Use the issue’s work type and target release to choose the appropriate reviewer. |

Use [GitHub’s Projects filters](https://docs.github.com/en/issues/planning-and-tracking-with-projects/customizing-views-in-your-project/filtering-projects) for a temporary view. A maintainer verifying shared saved views should read back the layout, filter, grouping, visible fields, sorting, and UI-only Slice by. Check that a known library item appears and an app-only item does not. A successful API write alone does not establish these results; see [shared setup limitations](https://github.com/Astraive/Glint/blob/main/docs/github-setup.md#verification-and-limitations).
