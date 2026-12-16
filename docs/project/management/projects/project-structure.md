# Use the shared project for library work

The organization’s **Glint — Master Development Roadmap** manages both roadmap streams. Keep library work on that project as issues in `Astraive/glint-library`; use the native Repository field to isolate it. Use [Astraive Projects](https://github.com/orgs/Astraive/projects) with the appropriate access. The [public project configuration](https://github.com/Astraive/Glint/blob/main/.github/project-management/project.json) describes intended fields and views, not current membership, permission grants, or a substitute project.

| Surface | Responsibility |
| --- | --- |
| Library issue | Identity, acceptance, hard dependencies, milestone, labels, merged links and review evidence. |
| Shared project | Prioritization and handoffs; board filtering, status, effort, and derived blocker visibility. |
| External backlog and publication ledger | Canonical authoring and durable reconciliation for published records. Keep them outside Git and off the board as attachments. |
| Repository docs and release artifacts | Documents are operating guidance. Actual versioned artifacts and verified support are governed by [versioning](../../../../VERSIONING.md) and the [acceptance gates](../delivery/acceptance-gates.md). |

## Add work without splitting its identity

Find the issue by full repository and issue number. Check its Projects sidebar or search for the issue within the board before adding it. Add the existing issue, not a copied draft or mirror. One issue keeps its one native milestone, labels, parent, and close reason regardless of which view shows it. The counterpart issue for an application-owned dependency stays in its owning repo.

Do not make the project public to fix a permission error. If you cannot inspect or edit the project, use the [library issue list](https://github.com/Astraive/glint-library/issues) and [milestones](https://github.com/Astraive/glint-library/milestones), and record the missing project step as pending. Never treat a lack of project visibility as proof that the project or item does not exist. Do not publish project membership, item IDs, screenshots, or audit exports from restricted sessions.
