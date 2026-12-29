import csv
import subprocess
import sys
import unittest
from pathlib import Path


def run_cli(*args):
    script = Path(__file__).resolve().parents[1] / "route_cli.py"
    return subprocess.run([sys.executable, str(script), *args], capture_output=True, text=True)


class CliTests(unittest.TestCase):
    def test_custom_report(self):
        proc = run_cli("--copper-um", "35", "--limit-mv", "20")
        self.assertEqual(proc.returncode, 0, proc.stderr)
        rows = list(csv.DictReader(proc.stdout.splitlines()))
        self.assertEqual(len(rows), 2)
        for row in rows:
            self.assertEqual(float(row["routed_mm"]), 2.5)
            self.assertLessEqual(float(row["routed_drop_mv"]), 20)

    def test_no_partial_report(self):
        proc = run_cli("--copper-um", "35", "-1")
        self.assertEqual(proc.returncode, 2)
        self.assertEqual(proc.stdout, "")
        self.assertIn("copper", proc.stderr)
