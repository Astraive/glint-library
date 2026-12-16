# Review and land a library change

1. Start from current `main` and the [reviewable issue](../issues/issue-structure.md). Use a short kebab-case branch segment under the team’s existing work prefix (for example, `codex/registry-fixtures`). Keep commits scoped and follow [the repository’s recorded conventions](../../../../CONTRIBUTING.md#commit-messages-and-pr-titles).
2. Use the [general PR template](../../../../.github/pull_request_template.md) or the [registry](../../../../.github/PULL_REQUEST_TEMPLATE/registry.md) or [theme](../../../../.github/PULL_REQUEST_TEMPLATE/theme.md) template when appropriate. A checked title has the form `type(scope): subject [TICKET-ID]`; for example, `test(registry): verify index-to-manifest matching [CAT-002]`. Reference the issue even for partial work. Use an automatic closing reference only once all criteria and downstream evidence needed for that issue are satisfied.
3. Document acceptance criterion by criterion. A registry PR must state whether it changes the schema, generated index, validators, or consumer contract. A theme PR needs the individual asset rights, exact tested environments, real preview provenance, package identity and version, and reported limits or rollback guidance. Nothing about the PR should imply the catalog is required to publish a theme.
4. Review and verify the exact head under the [governance rules](../../../../GOVERNANCE.md#review-policy). Use the current CODEOWNERS and enforce required checks; workflow, registry-generation, and licensing changes need explicit security review. Record what did not run. Do not interpret a successful Python dependency audit as a license or compatibility test for distributed themes.
5. Merge into `main` with a normal merge commit, never squash or rebase. After verifying the merged revision, attach a concise evidence receipt to the issue and close as completed only if the whole scope is accepted. Recheck readiness of dependent work rather than batch-closing it. Merging does not cut a tag, execute a release, or activate a theme.

## Existing verification commands

Run the relevant [contributor checks](../../../../CONTRIBUTING.md#prerequisites-and-local-verification) on the candidate. Keep the exact output or hosted run rather than copying a command list as if it passed.

```sh
python scripts/check-repository.py
python scripts/check-conventions.py --title "test(registry): verify index-to-manifest matching [CAT-002]"
pwsh -NoProfile -File scripts/check-powershell.ps1
```

The [schema guide](../../../../schemas/README.md#run-the-schema-tests) gives the draft registry fixture commands. Do not replace planned catalog-specific tests with generic repository checks. Dependabot PRs must meet the maintainer-reviewed title policy (`[REL-009]`), checks, and normal merge rules too. No automatic dependency merge is implied by this document.
