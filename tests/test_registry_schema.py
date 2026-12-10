"""CAT-001: validate synthetic discovery indices without resolving packages."""

import json
import unittest
from pathlib import Path

from jsonschema import Draft202012Validator

ROOT = Path(__file__).resolve().parents[1]
SCHEMA = ROOT / "schemas" / "registry-v1.schema.json"
FIXTURE = ROOT / "tests" / "fixtures" / "registry-schema" / "valid-index.json"


class RegistrySchemaTests(unittest.TestCase):
    def validator(self):
        self.assertTrue(SCHEMA.is_file(), "the registry v1 schema is missing")
        schema = json.loads(SCHEMA.read_text(encoding="utf-8"))
        return Draft202012Validator(schema)

    def fixture(self):
        return json.loads(FIXTURE.read_text(encoding="utf-8"))

    def test_schema_is_valid_draft_2020_12(self):
        validator = self.validator()
        self.assertEqual(
            validator.schema["$schema"], "https://json-schema.org/draft/2020-12/schema"
        )
        validator.check_schema(validator.schema)

    def test_valid_discovery_index_passes_without_package_files(self):
        self.validator().validate(self.fixture())

    def test_empty_package_list_is_a_valid_shape(self):
        index = self.fixture()
        index["packages"] = []
        self.validator().validate(index)

    def test_missing_integrity_is_rejected_at_package_entry(self):
        index = self.fixture()
        del index["packages"][0]["integrity"]
        errors = list(self.validator().iter_errors(index))
        self.assertEqual(len(errors), 1)
        error = errors[0]
        self.assertEqual(error.validator, "required")
        self.assertEqual(list(error.absolute_path), ["packages", 0])
        self.assertIn("'integrity'", error.message)

    def test_all_root_and_entry_fields_are_required(self):
        validator = self.validator()
        for keys, is_entry in (
            (("schemaVersion", "registryId", "name", "packages"), False),
            (("id", "kind", "name", "version", "path", "preview", "platforms"), True),
        ):
            for key in keys:
                with self.subTest(key=key, entry=is_entry):
                    index = self.fixture()
                    node = index["packages"][0] if is_entry else index
                    del node[key]
                    self.assertFalse(validator.is_valid(index))

    def test_unknown_fields_are_rejected(self):
        validator = self.validator()
        for is_entry in (False, True):
            with self.subTest(entry=is_entry):
                index = self.fixture()
                node = index["packages"][0] if is_entry else index
                node["runtimeMetadata"] = {}
                self.assertFalse(validator.is_valid(index))

    def test_unsupported_versions_and_blank_registry_fields_are_rejected(self):
        validator = self.validator()
        for field, value in (
            ("schemaVersion", 2), ("schemaVersion", True),
            ("registryId", " "), ("name", ""),
        ):
            with self.subTest(field=field, value=value):
                index = self.fixture()
                index[field] = value
                self.assertFalse(validator.is_valid(index))

    def test_invalid_fields_in_entries_are_rejected(self):
        validator = self.validator()
        for field, value in (
            ("id", "lantern"), ("id", "Example.lantern"),
            ("kind", "widget"), ("name", " "),
            ("version", "1.02.3"), ("version", "1.2.3-01"),
            ("version", "1.2.3\n"), ("version", "1.٢.3"),
            ("platforms", []), ("platforms", ["windows", "windows"]),
            ("platforms", ["android"]),
            ("integrity", "sha256:" + "a" * 63),
            ("integrity", "sha256:" + "A" * 64),
            ("integrity", "sha256:" + "a" * 64 + "\n"),
            ("integrity", "sha512:" + "a" * 64),
        ):
            with self.subTest(field=field, value=value):
                index = self.fixture()
                index["packages"][0][field] = value
                self.assertFalse(validator.is_valid(index))

    def test_nonportable_registry_locations_are_rejected_in_both_fields(self):
        validator = self.validator()
        for field in ("path", "preview"):
            for value in (
                "", "/images/x.png", "images//x.png", "images/", "./images/x.png",
                "images/../x.png", "images/.", "images/..", "C:/images/x.png",
                "images\\x.png", "https://example.invalid/x.png", "images/x?size=2",
                "images/x#part", "images/%2E.png", "images/x.png\n", "images/aux.png",
                "com¹/x.png", "images/note.", "images/name /x.png",
            ):
                with self.subTest(field=field, value=value):
                    index = self.fixture()
                    index["packages"][0][field] = value
                    self.assertFalse(validator.is_valid(index))


    def test_registry_paths_reject_unicode_line_separators(self):
        validator = self.validator()
        for field in ("path", "preview"):
            for separator in ("\u2028", "\u2029"):
                for location in (
                    f"images{separator}/leaf.png",
                    f"images{separator}//leaf.png",
                    f"images{separator}/",
                ):
                    with self.subTest(field=field, location=location):
                        index = self.fixture()
                        index["packages"][0][field] = location
                        self.assertFalse(validator.is_valid(index))

    def test_portable_unicode_names_remain_valid(self):
        index = self.fixture()
        index["packages"][0]["path"] = "catalog/灯籠"
        index["packages"][0]["preview"] = "images/Lantern Édition.png"
        self.validator().validate(index)


if __name__ == "__main__":
    unittest.main()
