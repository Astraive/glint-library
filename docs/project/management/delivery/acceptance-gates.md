# Accept the evidence, not the issue count

Each [L0–L3 milestone](../planning/milestones.md) has one existing gate issue. The gate is a decision, not an implementation ticket. Review the exact candidate revision and its dependencies, collect evidence by criterion, and record pass or no-go before setting the gate to Done.

| Gate | Evidence that moves it forward |
| --- | --- |
| L0 | Reviewed repository policies and owner decisions, layout and contributor links, asset provenance requirements, and evidence that approval by the library is optional. Outstanding rights decisions remain explicit. |
| L1 | Pinned schema and validator inputs, positive and negative fixture results, two clean index-build SHA-256 results, license-lint output, and the exact unprivileged workflow run. Schema-only fixture success is not a full validator or deterministic build. |
| L2 | Two original themes independently reviewed, per-asset license and attribution records, exact theme versions and digests, reproducible builds, and preview/accessibility receipts using permitted data. Do not label a mocked preview as native verification. |
| L3 | Actual catalog snapshot/version and hashes, app build/config used, default discovery and expected package import behavior, plus unavailable/offline behavior that preserves local use and independent sources. Verify authorized intake and takedown readiness without exercising them on real content unless separately approved. |

## Evidence and decision

For each criterion record the source issue and PR, commit or version and artifact digests, test command or reviewer method, observed result, and an evidence link. Where a platform claim is involved, name the OS build, session/compositor, WebView, GPU/driver and Glint version actually tested. Separate compile, schema, synthetic preview, and native evidence. Use **Pass**, **Fail**, **Not run**, or **Waived** with the approved exception and follow-up. Only claim a platform or environment the evidence covers.

Follow the gate issue’s designated receipt layout; examples under `reviews/gates/Ln/` are not evidence files until produced. Record dated pass/no-go, scope and exclusions, reviewer, unresolved P0 status, and approved P1 limitations. Use the implementation maintainer and an independent reviewer where available; document when review was self-certified, and obtain rights/security review and final approval where the gate requires it.

Missing mandatory evidence or an unresolved P0 means no-go. No waiver may override [unwaivable security, destructive-data, rights, or integrity constraints](../../../../SECURITY.md) or [governance](../../../../GOVERNANCE.md). Do not expose private reports or attach unlicensed assets as evidence. When a gate passes, close it with its receipt, read back the completed reason, and check each dependent’s own entry requirements. A green repository check, a closed dependency, or a merged PR is not on its own a gate decision or release authorization.
