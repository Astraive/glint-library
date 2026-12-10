# Schemas

This directory is for schemas describing the library's catalog data. [CAT-001](https://github.com/Astraive/glint-library/issues/19) owns the registry index schema; [CAT-003](https://github.com/Astraive/glint-library/issues/22) owns generation of the root `registry.json`. This directory does not yet define a schema.

An index describes how to discover a package. The package's own `glint.json` must validate independently against the manifest contract maintained in [Astraive/Glint](https://github.com/Astraive/Glint), not against a path in this repository.
