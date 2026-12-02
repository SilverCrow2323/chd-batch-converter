import json
import os
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

import chd_batch_converter as converter


class ConfigPathSafetyTests(unittest.TestCase):
    def test_load_and_save_refuse_symlinked_config_file(self):
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            config_dir = root / "config"
            config_dir.mkdir()
            outside = root / "outside.json"
            outside.write_text('{"sentinel":"keep"}', encoding="utf-8")
            config_file = config_dir / "chd-batch-converter.json"
            config_file.symlink_to(outside)
            with patch.object(converter, "CONFIG_DIR", config_dir), patch.object(converter, "CONFIG_FILE", config_file):
                self.assertEqual(converter.load_config(), converter.default_config())
                converter.save_config({"delete_sources": True})
            self.assertEqual(json.loads(outside.read_text(encoding="utf-8")), {"sentinel": "keep"})

    def test_load_ignores_oversized_preferences(self):
        with tempfile.TemporaryDirectory() as directory:
            config_dir = Path(directory)
            config_file = config_dir / "chd-batch-converter.json"
            config_file.write_bytes(b"x" * (converter.CONFIG_MAX_BYTES + 1))
            with patch.object(converter, "CONFIG_DIR", config_dir), patch.object(converter, "CONFIG_FILE", config_file):
                self.assertEqual(converter.load_config(), converter.default_config())

    def test_save_uses_private_atomic_regular_file(self):
        with tempfile.TemporaryDirectory() as directory:
            config_dir = Path(directory) / "config"
            config_file = config_dir / "chd-batch-converter.json"
            with patch.object(converter, "CONFIG_DIR", config_dir), patch.object(converter, "CONFIG_FILE", config_file):
                converter.save_config({"delete_sources": True})
            self.assertEqual(json.loads(config_file.read_text(encoding="utf-8")), {"delete_sources": True})
            if os.name == "posix":
                self.assertEqual(config_file.stat().st_mode & 0o777, 0o600)


if __name__ == "__main__":
    unittest.main()
