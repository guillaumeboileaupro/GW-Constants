# SPDX-License-Identifier: GPL-3.0-only
import contextlib
import hashlib
import io
import json
from pathlib import Path
import runpy
import tempfile
import unittest

SCRIPT = Path(__file__).resolve().parents[1]/"scripts/notebook_evidence.py"


class EvidenceTests(unittest.TestCase):
    def setUp(self):
        self.module = runpy.run_path(str(SCRIPT))

    def test_command_and_files(self):
        with tempfile.TemporaryDirectory() as root:
            out = Path(root)/"evidence"
            with contextlib.redirect_stdout(io.StringIO()) as stdout:
                self.assertEqual(self.module["main"]([str(out)]), 0)
            evidence = json.loads((out/"evidence.json").read_text())
            self.assertEqual(json.loads(stdout.getvalue()), evidence)
            self.assertEqual(set(evidence["environment"]["toolchains"]), {"python", "cpp", "rust"})
            content = (out/"constants.json").read_bytes()
            self.assertEqual(evidence["files_sha256"]["constants.json"],
                             hashlib.sha256(content).hexdigest())
            for row in json.loads(content):
                self.assertEqual(float(row["value"]), row["binary64"])
            with self.assertRaises(FileExistsError):
                self.module["write"](out, ("python",))

    def test_language_selection(self):
        checks = self.module["build"](("python",))[1]["checks"]
        self.assertNotIn("rust_value_mismatches", checks)
        for languages in ((), ("python", "python"), ("julia",)):
            with self.assertRaises(ValueError):
                self.module["build"](languages)

    def test_changed_constant_is_reported(self):
        globals_ = self.module["build"].__globals__
        real = globals_["_python"]

        def changed(names, directory):
            table, tool = real(names, directory)
            return {**table, "C_M_S": globals_["_bits"](3e8)}, tool

        globals_["_python"] = changed
        evidence = self.module["build"](("python",))[1]
        self.assertFalse(evidence["passed"])
        self.assertEqual(evidence["checks"]["python_value_mismatches"]["value"], 1)


if __name__ == "__main__":
    unittest.main()
