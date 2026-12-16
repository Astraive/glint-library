# Keep the dependency graph truthful

A **parent** groups work, **blocked by** means a direct hard prerequisite, and **related** provides context. A milestone groups delivery; its position is not a native dependency. Record the requirement and specific expected output on the consuming issue. The canonical body’s **Depends On** list and native **Blocked by** links should agree; missing native links are not permission to ignore documented blockers.

## Typical catalog chain

- [CAT-002](https://github.com/Astraive/glint-library/issues/21) needs the library index schema, [asset-license metadata](https://github.com/Astraive/glint-library/issues/13), and the application-owned [manifest fixtures](https://github.com/Astraive/Glint/issues/76). Compare the pinned fixtures and outcomes rather than inferring acceptance from a linked issue’s title.
- [CAT-003](https://github.com/Astraive/glint-library/issues/22) consumes the validator’s contract; [CAT-004](https://github.com/Astraive/glint-library/issues/23) then owns integrating generation and validation into the workflows.
- [LREL-002](https://github.com/Astraive/glint-library/issues/40) depends on the app’s [default registry integration](https://github.com/Astraive/Glint/issues/189) as well as local preview, accessibility, and intake work. It provides a real prerequisite for the app’s [M4 acceptance gate](https://github.com/Astraive/Glint/issues/263).
- Optional future signing research and an extra example theme are [L3 context](https://github.com/Astraive/glint-library/issues/41), not hard launch blockers merely because they appear under the same milestone.

## Reconcile before changing native links

1. Match the stable ID, full repo and issue number at both ends against the authorized backlog and the published source. Read both current native relationships before editing. Repository issue numbers alone are not cross-repository identities.
2. Check that the child has no conflicting parent and that directed hard edges do not introduce a cycle. Add only explicit direct links: GitHub can show the inverse; do not encode transitive or soft lines as hard blockers.
3. If existing publication is only text-linked, treat the body’s cited requirement as operative while reconciliation is pending. For example, the roadmap’s published text and native child count can differ; neither is complete without checking the living issue identities.
4. Use the authorized [publication and reconciliation process](https://github.com/Astraive/Glint/blob/main/docs/backlog-publication.md), read links back, and leave unverified endpoints or conflicting records for the owner. No reparenting, duplicate creation, bulk body edits, or state changes are implied by a missing metadata link.

A prerequisite’s Done state is a useful signal, not proof that its artifact or interface satisfies this consumer. Confirm the exact version and receipt before moving a dependent to Ready.
