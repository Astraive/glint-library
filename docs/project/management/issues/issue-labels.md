# Apply library labels

The [shared label registry](https://github.com/Astraive/Glint/blob/main/.github/project-management/labels.json) supplies exact names, hex colors, and descriptions. The [live library labels](https://github.com/Astraive/glint-library/labels) are the operational inventory. Reuse the configured names and colors; do not add lookalikes, erase default GitHub/Dependabot labels, or prune shared app labels from the library repository.

| Family | Assignment |
| --- | --- |
| `priority:P0` / `P1` / `P2` / `P3` | One priority. Impact and hard gates determine it, not effort. The registry uses `#FF6476`, `#FFC65A`, `#B9C0CC`, and `#727A89`, respectively. |
| `size:S` / `M` / `L` / `XL` | One estimate band. XL is reserved for coordination containers, not a large implementation ticket. |
| `type:*` | One [work type](issue-types.md) from the shared registry. An issue form’s prefilled label is not a final triage decision. |
| `kind:roadmap` / `epic` / `task` / `gate` | One structural kind, separate from work type and the native issue type. |
| `area:*` | One owning library area from the table below. Split work if two areas have independently acceptable results. |
| `platform:*` | Use `platform:all` for portable work. For a platform-specific preview or verification ticket, use the applicable existing labels. A platform label is a work target, not a support claim. |
| `path:critical` | Derived only from the maintained effort-weighted hard-dependency graph. P0 does not imply critical-path membership. |

| Ticket family | Library area |
| --- | --- |
| `LIB` | `area:library-foundation` |
| `CAT` | `area:catalog` |
| `LTH` | `area:official-themes` |
| `LCOM` | `area:community` |
| `LLEG` | `area:licensing` |
| `LQA` | `area:library-quality` |
| `LREL`, library roadmap | `area:library-release` |

Use `breaking` for a declared incompatible contract change with migration notes; preserve `dependencies`, `github_actions`, and ecosystem labels such as `python` on bot PRs. The [release-note configuration](../../../../.github/release.yml) groups PRs by their labels and excludes `type:duplicate`. It does not publish anything. Maintainer-assigned catalog designations such as official, featured, or verified are not workflow labels; follow [governance](../../../../GOVERNANCE.md) rather than inventing an issue label or self-declaring trust.

When a registry value is missing or differs, compare its name, color (case-insensitive), description, and current usage. Take the proposed correction to the shared owner and re-read the single affected object after any authorized change. Avoid broad configuration apply on an existing board.
