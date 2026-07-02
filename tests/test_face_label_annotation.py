from __future__ import annotations

from pathlib import Path
import unittest


class FaceLabelAnnotationTest(unittest.TestCase):
    def test_front_case_face_label_script_defaults_to_review_copy(self) -> None:
        script = Path(__file__).resolve().parents[1] / "scripts" / "annotate_face_labels.py"
        source = script.read_text(encoding="utf-8")

        self.assertIn('default="models/macintosh_ipad_lcd_case_front_face_labels.FCStd"', source)
        self.assertIn('default="exports/front_case_shell_face_labels.csv"', source)
        self.assertIn('default="front_case_shell"', source)
        self.assertIn('default="F"', source)

    def test_face_label_script_keeps_normals_normalized_in_csv(self) -> None:
        script = Path(__file__).resolve().parents[1] / "scripts" / "annotate_face_labels.py"
        source = script.read_text(encoding="utf-8")

        self.assertIn("def scaled(vector: App.Vector, factor: float) -> App.Vector:", source)
        self.assertIn("label_point = point + scaled(normal, marker_radius * 3.0)", source)
        self.assertIn("placement=App.Placement(label_point + scaled(normal, marker_radius * 2.0), App.Rotation())", source)
        self.assertNotIn("normal.multiply", source)

    def test_face_label_csv_uses_lf_line_endings(self) -> None:
        script = Path(__file__).resolve().parents[1] / "scripts" / "annotate_face_labels.py"
        source = script.read_text(encoding="utf-8")

        self.assertIn('csv.writer(handle, lineterminator="\\n")', source)


if __name__ == "__main__":
    unittest.main()
