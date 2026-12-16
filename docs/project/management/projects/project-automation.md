# Automate intake without automating approval

Use the existing shared [GitHub setup](https://github.com/Astraive/Glint/blob/main/docs/github-setup.md) and [backlog publisher](https://github.com/Astraive/Glint/blob/main/docs/backlog-publication.md) for their separate jobs. Static configuration defines labels, milestones, fields, and views. Publication owns canonical issue identities, membership, and native links; do not run a second publisher or a full configuration apply just to repair a missing item.

| Event | Handling |
| --- | --- |
| Maintainer publishes a canonical item | Add the existing library issue once, with the authorized scope and ledger reconciliation. Compare by issue identity; a missing board card is not a reason for a new issue. |
| A contributor opens a bug or theme proposal | Triage before assigning a milestone or moving beyond Backlog. A possible auto-add rule must be scoped to the library and tagged intake that has been approved for visibility. Exclude PRs, unrelated repo items, and bot PRs. |
| New item arrives | Backlog is a safe initial status for untriaged work. Do not replace a verified existing status on re-add or bulk import. |
| Label, milestone, or dependency changes | The authorized owner updates the issue first and reconciles only the specific mirrored or derived fields. Do not run a bidirectional bulk sync. |
| PR merges or issue closes | The independent acceptance review and closure record decide Done. Never treat a merged partial PR, duplicate closure, or unverified artifact as a completed deliverable. |
| Issue reopens | Recheck its acceptance evidence and any dependents. Do not auto-unblock unrelated work or destroy the original receipt. |

Before turning on a new project workflow, inspect [GitHub’s built-in workflow semantics](https://docs.github.com/en/issues/planning-and-tracking-with-projects/automating-your-project/using-the-built-in-automations). Test the same filter against a known qualifying and nonqualifying item, confirm repo scope, and verify its live option afterward. Use explicit backfill for an existing item only if it is missing and authorized. Avoid project status sync modes that create or close issues without the reviewer’s disposition.

The current [repository checks](../../../../.github/workflows/repository-checks.yml) and [security analysis](../../../../.github/workflows/security-analysis.yml) validate repository files, draft schema fixtures, and workflow tooling. They do not publish a registry, assess theme rights, implement a catalog build, or manipulate project items. No new workflow, credential, release trigger, or board automation is activated by this guide.
