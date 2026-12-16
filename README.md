# Glint Library

`Astraive/glint-library` is the **official public theme library maintained by the Glint team**. It is an independent distribution repository, not a submodule of the main application repository, [`Astraive/Glint`](https://github.com/Astraive/Glint).

## Status: foundation only

This repository currently contains **foundation infrastructure and layout documentation**: governance and policy files, local Git hooks, read-only check scripts, GitHub templates and workflows, and guidance for the catalog directories.

- There are **no themes** yet.
- The [draft registry v1 schema](schemas/registry-v1.schema.json) describes discovery metadata. It is not frozen, and there is **no root `registry.json`** yet.
- There are **no theme-validation or registry-build workflows** yet. They will be added with the catalog and quality tickets, not stubbed ahead of time.
- The application repository has pre-release source for the CLI, daemon, and desktop manager. See the [Glint CLI reference](https://github.com/Astraive/Glint/blob/main/docs/cli/reference.md#commands) for which commands are implemented.

Nothing here should be read as a shipped catalog. See [CHANGELOG.md](CHANGELOG.md) for exactly what exists.

## This library is optional

The library is the **planned default** registry source, **not a gatekeeper**. Theme authors do not need approval from this repository or the Glint maintainers to publish independently. The [community publishing design](https://github.com/Astraive/Glint/blob/main/docs/plan/05-distribution/community-theme-publishing.md#independent-publishing-is-a-first-class-feature) describes these routes:

1. **A single-theme Git repository.** Put `glint.json` and the built output at the repository root. Installing directly by Git URL and ref is planned.
2. **Your own multi-theme registry.** Host a `registry.json` with theme subfolders. Adding and browsing custom registries in the CLI is planned.
3. **A portable `.glint` file.** Publish the file on your own site or share it directly. The current CLI source implements local import without activating the theme: `glint theme import PATH`.
4. **An optional submission here** for discovery and curation once intake opens. See [CONTRIBUTING.md](CONTRIBUTING.md).

These are distribution formats of the same package, not separate runtime types. The package format never depends on this repository's internal tree.

## Repository layout

These paths are tracked today. The four catalog directories contain contributor guidance, and `schemas/` also contains the draft discovery schema. None contains published catalog data.

| Path | What belongs here |
| --- | --- |
| [`themes/`](themes/README.md) | Curated theme contributions and their package files. |
| [`collections/`](collections/README.md) | Maintainer-curated groups of catalog entries. |
| [`previews/`](previews/README.md) | Preview assets for catalog browsing. |
| [`schemas/`](schemas/README.md) | Schemas for the library's catalog data. |
| `scripts/` | Repository checks and future catalog tooling. |
| `.github/workflows/` | Existing repository checks; catalog-specific workflows are planned. |

The [Glint distribution plan](https://github.com/Astraive/Glint/blob/main/docs/plan/05-distribution/registry-and-glint-library.md#suggested-glint-library-layout) describes the intended catalog. The generated root `registry.json`, named collections, and catalog workflows are still planned. Do not add placeholder themes or a hand-written index.

Registry metadata is for discovery. An installed theme's own `glint.json` must validate independently, including when the theme is distributed through a different Git repository or a portable `.glint` file. This tree is not part of the theme package format.

## Licensing

Repository code and documentation are MIT licensed ([LICENSE](LICENSE)). **Each theme declares its own asset, font, and icon licenses**; the MIT license of this repository does not automatically cover them. See [GOVERNANCE.md](GOVERNANCE.md).

## Project management

Labels, milestones, and the GitHub Project (`Glint — Master Development Roadmap`) are defined in the **`Astraive/Glint`** repository only, under `.github/project-management/`. Its `configure-github.ps1` script manages both repositories. Library tickets use the prefixes `LIB`, `CAT`, `LTH`, `LCOM`, `LLEG`, `LQA`, and `LREL`, and library milestones are `L0` to `L3`. Detailed backlog records live outside Git.

## Local checks

Python 3.12+ (standard library only), PowerShell 7, and Git:

```sh
python scripts/check-repository.py
python scripts/check-conventions.py --title "docs(repo): clarify policy links [LIB-001]"
pwsh -NoProfile -File scripts/check-powershell.ps1
```

See [the schema guide](schemas/README.md#run-the-schema-tests) to run the registry schema tests. Opt-in local hooks are described in [.githooks/README.md](.githooks/README.md).

## Policies

- [CONTRIBUTING.md](CONTRIBUTING.md), [GOVERNANCE.md](GOVERNANCE.md), [SECURITY.md](SECURITY.md), [SUPPORT.md](SUPPORT.md), [VERSIONING.md](VERSIONING.md), [CODE_OF_CONDUCT.md](CODE_OF_CONDUCT.md)

## Documentation index

- [Repository documentation](docs/README.md)
