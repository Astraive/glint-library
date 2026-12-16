# Glint Library naming conventions

Glint Library is the asset catalog. Choose portable, descriptive paths and keep published asset IDs stable.

## Paths and filenames

- Use lowercase kebab-case for the repository slug (`glint-library`), ordinary directories (`icon-packs/`), and documentation files (`catalog-layout.md`).
- Keep conventional entry-point names such as `README.md`, `AGENTS.md`, `LICENSE`.
- Use slash-separated branch names with kebab-case segments, such as `codex/icon-packs`; follow the existing repository commit convention. Avoid paths that differ only by case.

## Asset catalog

- Use kebab-case for themes, wallpapers, icon packs, fonts, presets, asset identifiers and metadata filenames: `midnight-blue/`, `mountain-sunset.webp`, `minimal-dark/`, `inter-regular.woff2`, `minimal-workspace`, `aurora-night`, and `theme-manifest.json`.
- Shader filename: `ocean_waves.wgsl`; JSON key: `previewImage`; TOML key: `preview_image`.
- Namespaced asset ID: `glint:wallpaper:aurora-night`; display name: Aurora Night.
- Proposed layout examples: `wallpapers/{static,animated,interactive}/`, `themes/midnight-blue/{manifest.json,preview.webp}`, `icon-packs/`, `fonts/`, `shaders/`, `widgets/`, `cursors/`, `presets/`, and `schemas/`.

## Compatibility and verification

Keep JSON metadata keys camelCase and TOML keys snake_case where each format calls for them. Do not rename existing metadata keys, IDs, or schema paths without a coordinated migration.

Run the repository’s configured catalog, schema, and asset checks. Check capitalization in manifest paths and documentation links.

Examples illustrate conventions and proposed layouts, not current implementation or support.
