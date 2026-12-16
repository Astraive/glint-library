# Prioritize by catalog impact and hard prerequisites

| Priority | Library decision rule |
| --- | --- |
| P0 | A release/gate cannot pass without it, or the work addresses a non-waivable data, integrity, or rights failure. State the specific gate or affected artifact. |
| P1 | Required capability or meaningful risk reduction, such as license lint, accessibility evidence, or an intake checklist. |
| P2 | Planned work that does not unlock the current gate, such as catalog organization or packaging polish when its readiness conditions are met. |
| P3 | Optional improvement or time-boxed proposal; protect current blockers from displacement unless scope is explicitly reapproved. |

Verify hard blockers before scheduling. [Index validation](https://github.com/Astraive/glint-library/issues/21) needs both usable contract fixtures and asset-license metadata; [index generation](https://github.com/Astraive/glint-library/issues/22) cannot be made Ready by raising its priority. An [extra starter theme](https://github.com/Astraive/glint-library/issues/37) is optional scope, not a substitute for the two required rights-cleared original themes and their verified previews. For new research, state what evidence would change the priority or decision.

## Size a complete slice

Use S for at most one person-day, M for more than one and at most three, and L for more than three and at most five. XL is a coordination container (up to eight coordination person-days), never an atomic build. Count evidence preparation, rights checks, fixture creation, and review when sizing; record effort separately from the calendar. Split a large issue around independently testable outcomes rather than assigning XL to an unresolved implementation.

## Identify the actual critical path

Start at the next [acceptance gate](../delivery/acceptance-gates.md), trace direct hard prerequisites including the [app-side contracts](../issues/issue-dependencies.md), and read the actual proof before considering them satisfied. If calculating the longest hard-dependency path, use estimated effort for atomic tasks only and the maintained acyclic graph. Use the canonical derived `path:critical` rule and leave it unset if the inputs are missing. An optional related issue and a P0 label are not evidence of path membership. Re-evaluate when scope or a confirmed blocker changes; do not convert the estimate into a promised date.
