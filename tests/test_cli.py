import re
import subprocess
import sys
import unittest
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
PROGRAM = ROOT / ("bminor.exe" if sys.platform == "win32" else "bminor")


class CliTests(unittest.TestCase):
    def run_compiler(self, mode, sample):
        return subprocess.run(
            [str(PROGRAM), mode, f"examples/{sample}"],
            cwd=ROOT,
            capture_output=True,
            text=True,
            timeout=10,
        )

    def test_tokens_include_identifier_and_source_position(self):
        result = self.run_compiler("--tokens", "example.bminor")
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertEqual(result.stderr, "")
        self.assertEqual(
            result.stdout.splitlines()[0],
            'examples/example.bminor:1:1 id "puts"',
        )

    def test_ast_contains_main_function_and_if_statement(self):
        result = self.run_compiler("--ast", "example.bminor")
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertEqual(result.stderr, "")
        self.assertTrue(result.stdout.startswith('Program '))
        self.assertIn('FuncDecl "main"', result.stdout)
        self.assertIn('IfStmt "if"', result.stdout)

    def test_invalid_input_reports_an_error_and_returns_one(self):
        result = self.run_compiler("--ast", "invalid.bminor")
        self.assertEqual(result.returncode, 1, result.stderr)
        self.assertRegex(
            result.stderr,
            re.compile(r"^examples/invalid\.bminor:2:\d+: .+", re.MULTILINE),
        )
        self.assertIn("invalid character", result.stderr)
