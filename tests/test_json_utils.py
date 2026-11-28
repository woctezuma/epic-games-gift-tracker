import json
import os
import tempfile
import unittest

from src.json_utils import load_json, load_json_failsafe, save_json


class TestLoadJsonFailsafe(unittest.TestCase):
    def test_missing_file_returns_empty_dict(self):
        self.assertEqual(load_json_failsafe("nonexistent/path/file.json"), {})


class TestSaveAndLoadJson(unittest.TestCase):
    def test_roundtrip_creates_parent_directories(self):
        with tempfile.TemporaryDirectory() as tmpdir:
            fname = os.path.join(tmpdir, "nested", "data.json")
            data = [{"title": "A", "firstSeenDate": "2024-12-01T00:00:00+00:00"}]
            save_json(data, fname)
            self.assertEqual(load_json(fname), data)

    def test_prettify_writes_sorted_indented_json(self):
        with tempfile.TemporaryDirectory() as tmpdir:
            fname = os.path.join(tmpdir, "data.json")
            save_json({"b": 1, "a": 2}, fname, prettify=True)
            with open(fname, encoding="utf8") as file:
                content = file.read()
            self.assertEqual(json.loads(content), {"a": 2, "b": 1})
            self.assertIn('\n  "a": 2,', content)


if __name__ == "__main__":
    unittest.main()
