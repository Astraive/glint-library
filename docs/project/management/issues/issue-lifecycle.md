# Take an issue from intake to closure

Use the [shared project’s status vocabulary](../projects/project-fields.md). Verification is a distinct review step within **In Review**, or a separate gate ticket when it is a milestone decision. Do not add a field value just to make a board reflect activity.

| Status | Required observation |
| --- | --- |
| Backlog | A proposal has an owner area or is awaiting triage. Scope, rights, and fixture availability may still be unknown. |
| Ready | The deliverable is atomic, criteria and evidence method are clear, each hard prerequisite is satisfied, and required rights, fixtures, or test access are available. A reviewer can tell what success looks like. |
| In Progress | A contributor accepted the work; link the candidate branch or PR when it exists. A planned assignment is not evidence of work. |
| In Review | Review the exact diff/artifact and provenance; gather the verification receipt and resolve concerns. A merged prerequisite or green schema fixture is not complete catalog evidence. |
| Blocked | A named hard prerequisite, rights decision, environment, or other necessary evidence prevents advancement. Record what would release it and keep unrelated work moving. |
| Done | The reviewer verified every criterion and required merge; the issue is closed as completed, with the links and limitations recorded. For gates, the signed decision must also exist. |

Check for duplicates and repo ownership before triage. An optional community theme can remain a proposal without a milestone assignment or an implied acceptance. Missing license grant or native evidence is a blocker, not a styling task. Do not open multiple partial PRs in place of finishing the same issue.

Use a non-completed closure for duplicates, withdrawn work, or explicitly rejected scope. Explain the decision, link the replacement if applicable, and do not count it as delivered. If material evidence changes, reopen the same issue and restore an honest active state before reconsidering work it unblocks. A board’s closed-item or merged-PR rule is not acceptance authority. See [gate evidence](../delivery/acceptance-gates.md) and the [PR workflow](../delivery/pull-request-workflow.md).
