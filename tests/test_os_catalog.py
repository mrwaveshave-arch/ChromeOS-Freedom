import json
import unittest
from pathlib import Path

import chromeos_freedom as app


class OperatingSystemCatalogTests(unittest.TestCase):
    def test_catalog_has_multiple_categories_and_many_entries(self):
        self.assertGreaterEqual(len(app.OS_OPTIONS), 35)
        categories = {item["category"] for item in app.OS_OPTIONS}
        self.assertGreaterEqual(len(categories), 5)

    def test_every_record_has_required_fields(self):
        for item in app.OS_OPTIONS:
            with self.subTest(os=item.get("name")):
                self.assertTrue(item.get("name"))
                self.assertTrue(item.get("category"))
                self.assertTrue(item.get("architectures"))
                self.assertTrue(item.get("status"))
                self.assertTrue(item.get("url"))

    def test_architecture_recommendations_are_separated(self):
        expected = {
            "x86_64": "Windows 11 (x64)",
            "arm64": "Windows 11 (ARM64)",
            "armv7": "Arch Linux ARM",
            "x86": "antiX",
        }
        for architecture, expected_name in expected.items():
            with self.subTest(architecture=architecture):
                matches = app.recommend_os({"architecture": architecture, "ram_gb": 8})
                names = {item["name"] for item in matches}
                self.assertIn(expected_name, names)
                self.assertTrue(all(architecture in item["architectures"] for item in matches))
                self.assertTrue(all(item.get("recommend_for_wizard", True) for item in matches))

    def test_legacy_and_recovery_entries_are_browse_only(self):
        by_name = {item["name"]: item for item in app.OS_OPTIONS}
        self.assertFalse(by_name["Windows 10 (x64, legacy)"].get("recommend_for_wizard", True))
        self.assertFalse(by_name["ChromeOS Recovery (original OS)"].get("recommend_for_wizard", True))

    def test_device_catalog_shape(self):
        data = json.loads((Path(__file__).resolve().parents[1] / "data" / "devices.json").read_text(encoding="utf-8"))
        self.assertIsInstance(data["devices"], list)
        self.assertGreaterEqual(len(data["devices"]), 30)


if __name__ == "__main__":
    unittest.main()
