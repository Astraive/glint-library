# Schemas

The [draft registry v1 schema](registry-v1.schema.json) defines the shape of a discovery index: registry identity and display name, plus package IDs, versions, locations, platform lists, and CI-generated SHA-256 values. Both `path` and `preview` are portable paths relative to the index root, not URLs or paths inside an installed package. The schema does not prescribe a `themes/` directory.

A matching index is not runtime metadata or proof that an artifact is authentic. The schema does not read packages, compare hashes to bytes, or check that entries match manifests. An installed package's `glint.json` must independently pass the manifest validation maintained in [Astraive/Glint](https://github.com/Astraive/Glint).

[CAT-002](https://github.com/Astraive/glint-library/issues/21) owns index-to-manifest checks, and [CAT-003](https://github.com/Astraive/glint-library/issues/22) owns generating the real root `registry.json`. There is no published registry index yet.

## Run the schema tests

```sh
python -m pip install -r .github/requirements-schema-tests.txt
python -m unittest discover -s tests
```

The synthetic fixture was authored for these tests under this repository's [MIT license](../LICENSE). Its paths and digest are examples, not actual catalog content.
