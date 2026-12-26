# SPDX-License-Identifier: MIT
import csv
from pathlib import Path
import subprocess
import sys
import unittest

from recycle import scenario

HERE = Path(__file__).resolve().parent
DATA = HERE.parent / "research" / "model"


class Scenarios(unittest.TestCase):
    def test_targets(self):
        self.assertEqual(scenario()["recovery"], .646)
        self.assertEqual(scenario()["intensity"], .44)
        self.assertAlmostEqual(scenario()["minimum_collection_for_target"], .70 / .8075)
        self.assertIsNone(scenario(target=".85")["minimum_collection_for_target"])
        self.assertEqual(scenario(target=".8075")["minimum_collection_for_target"], 1)
        self.assertEqual(scenario(r=0, target=0)["minimum_collection_for_target"], 0)
        self.assertIsNone(scenario(gamma=0)["minimum_collection_for_target"])
        self.assertEqual(scenario(other=-.2)["intensity"], .1)

    def test_invalid_inputs(self):
        for params in [dict(c=80), dict(r=-.1), dict(gamma="NaN"), dict(factor="Inf"),
                       dict(electricity=-1), dict(target=""), dict(other="NaN")]:
            with self.assertRaises(ValueError):
                scenario(**params)

    def test_csv(self):
        run = subprocess.run([sys.executable, str(HERE / "recycle.py"), "--csv",
                              str(HERE / "scenarios.csv")], capture_output=True, text=True, check=True)
        rows = list(csv.DictReader(run.stdout.splitlines()))
        self.assertEqual(len(rows), 4)
        self.assertEqual(rows[1]["recovery"], "0.72675")
        self.assertEqual(rows[3]["minimum_collection_for_target"], "")

    def test_archive(self):
        count = 0
        for kind in ("recovery", "carbon"):
            for suffix in ("", "_surface"):
                with (DATA / f"standard_{kind}{suffix}.csv").open(encoding="utf-8-sig") as f:
                    for row in csv.DictReader(f):
                        if kind == "recovery":
                            value = scenario(row["c"], row["gamma"], row.get("r", ".85"))
                            self.assertAlmostEqual(value["recovery"], float(row["R"]), places=12)
                        else:
                            value = scenario(electricity=row.get("e", row.get("electricity")),
                                             factor=row.get("f", row.get("factor")),
                                             other=row.get("other", ".14"))
                            self.assertAlmostEqual(value["intensity"], float(row["intensity"]), places=12)
                        count += 1
        self.assertEqual(count, 2183)
