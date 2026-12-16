# Write a library issue

Use the [issue chooser](https://github.com/Astraive/glint-library/issues/new/choose) for a public repository defect, a maintainer backlog task, or a theme proposal. Theme proposals do not imply that intake is open or that an asset has been approved. Application, runtime, SDK, manifest, and package-format work belongs in the repository that owns those contracts. Route undisclosed security or hostile-package reports through the [private process](../../../../SECURITY.md), not a public issue, board draft, or pull request.

## Identity and routing

A published planning ticket uses `[ID] Verb and outcome`, a stable uppercase [library prefix](../planning/roadmap-and-epics.md), and its GitHub issue URL. Do not invent an issue number. The public bug and theme forms have their own initial title prefixes; during triage, add the appropriate classification and allocate a stable ID only if the report becomes canonical backlog work. Do not replace the intake report with a duplicate ticket without linking it and explaining the disposition.

## Write enough for a reviewer to decide

| Section | What to record |
| --- | --- |
| Metadata | Stable ID, owning area, kind, work type, priority, size, applicable platforms, milestone, parent and named owner once accepted. |
| Summary and scope | One checkable outcome, the user or maintainer it serves, in-scope files/contracts, and explicit non-goals. |
| Requirements and criteria | Numbered requirements and checkboxes stating expected observations. Label any separate issue that owns the fixture, contract, preview, or release. |
| Test and negative cases | Exact input fixture or artifact revision, test method, expected result, required environment, and independent evidence. Missing license information and mismatched index-to-manifest records are separate cases. |
| References and dependencies | Link the source path and heading, exact consumer contract where relevant, and each direct hard prerequisite. Keep related links separate. |
| Review and disposition | Link the merged PR, checks or manual receipts, negative-case results, limitations, reviewer, and reason before completed closure. |

For [CAT-002](https://github.com/Astraive/glint-library/issues/21), the unit of work is index-to-manifest validation. Include schema-valid input, missing manifest, missing license data, and duplicate ID/version cases with explicit expected outcomes. The [draft index schema](../../../../schemas/README.md) alone does not prove those cases or prove that a package loads.

The external source record and the publication ledger are not public repo artifacts. Do not copy ticket dumps or reconcile by rewriting a complete published body; use the [shared publication procedure](https://github.com/Astraive/Glint/blob/main/docs/backlog-publication.md) when a tracked ticket needs maintenance.
