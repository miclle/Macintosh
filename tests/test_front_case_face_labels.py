from __future__ import annotations

import csv
from pathlib import Path
import unittest


class FrontCaseFaceLabelsTest(unittest.TestCase):
    def test_lower_inner_back_wall_face_is_removed(self) -> None:
        labels_path = Path(__file__).resolve().parents[1] / "exports" / "front_case_shell_face_labels.csv"
        with labels_path.open(encoding="utf-8", newline="") as handle:
            rows = list(csv.DictReader(handle))

        old_f009_faces = [
            row
            for row in rows
            if row["object"] == "front_case_shell"
            and float(row["area"]) > 9000.0
            and abs(float(row["bbox_ymin"]) - 18.0) < 0.001
            and abs(float(row["bbox_ymax"]) - 18.0) < 0.001
            and float(row["bbox_xmin"]) <= -112.0
            and float(row["bbox_xmax"]) >= 112.0
            and abs(float(row["bbox_zmin"]) - 14.0) < 0.001
            and float(row["bbox_zmax"]) >= 58.0
        ]

        self.assertEqual(old_f009_faces, [])


if __name__ == "__main__":
    unittest.main()
