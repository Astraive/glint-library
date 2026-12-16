# Plan catalog work from the roadmap

The [library roadmap](https://github.com/Astraive/glint-library/issues/4) covers one outcome: an official, optional catalog discoverable from the app without making the catalog a prerequisite to use or publish themes. Publish new work under the existing issue hierarchy, not a parallel roadmap. The milestone tells reviewers when to seek acceptance; the epic tells contributors which outcome owns the work.

| Epic family | What it owns |
| --- | --- |
| `LIB` | Repository foundation, governance, catalog tree, and where built assets should live. |
| `CAT` | Registry schema, manifest validation, deterministic index generation, collections, and registry workflows. |
| `LTH` | Original starter themes and real previews, with review of scope and supported environment claims. |
| `LCOM` | Optional submission, public contribution guidance, and takedown handling; no public vulnerability details. |
| `LLEG` | Asset, font, icon and other rights requirements; attribution and license lint. |
| `LQA` | Catalog CI acceptance, accessibility evidence, reviewer checklist, and gates. |
| `LREL` | Independent theme and registry versioning, artifact distribution, launch and maintenance. |

## Make a requirement reviewable

1. Identify the owning source and its exact heading, such as the [catalog governance design](https://github.com/Astraive/Glint/blob/main/docs/plan/05-distribution/registry-and-glint-library.md#library-management-governance), and distinguish binding policy from a proposed mechanism.
2. Reuse the current epic and make one issue per checkable outcome. Put schema contract, validator, generator, and agreement on deployment in separate issues; do not claim the draft schema implements them. Capture the expected artifacts, the required negative cases, and the identity of any counterpart consumer.
3. Choose a native library milestone and add the [direct prerequisites](../issues/issue-dependencies.md). Cross-milestone work can share the same parent; that does not make the parent a hard blocker.
4. Link verification to the atomic issue. Add an epic signoff summary only after all in-scope children have accepted evidence or an explicit approved scope decision. Aggregate milestone receipts at the roadmap, without turning a list of merged PRs into a release claim.

The [independent publishing design](https://github.com/Astraive/Glint/blob/main/docs/plan/05-distribution/community-theme-publishing.md#independent-publishing-is-a-first-class-feature) is a standing boundary: Git repositories, other registries and standalone packages remain valid distribution choices. Changes to that boundary, or to rights and trust decisions, require the [governance process](../../../../GOVERNANCE.md) and cannot be made by renaming board fields.
