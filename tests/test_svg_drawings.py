from __future__ import annotations

import subprocess
import sys
from pathlib import Path
import unittest
import xml.etree.ElementTree as ET


class SvgDrawingsTest(unittest.TestCase):
    def test_svg_drawing_generator_outputs_all_faces_and_dimensions(self) -> None:
        repo = Path(__file__).resolve().parents[1]
        script = repo / "scripts" / "generate_svg_drawings.py"
        output = repo / "exports" / "macintosh_ipad_lcd_case_drawings.svg"

        subprocess.run([sys.executable, str(script)], cwd=repo, check=True)

        self.assertTrue(output.exists())
        source = output.read_text(encoding="utf-8")
        for label in (
            "Front face",
            "Rear face",
            "Left side",
            "Right side",
            "Top face",
            "Bottom face",
            "230 mm overall width",
            "LCD 210 mm",
            "LCD 160 mm",
            "handle 98.6 mm",
            "vent run 134 mm",
            "integral closed bottom face",
        ):
            self.assertIn(label, source)

        root = ET.parse(output).getroot()
        self.assertEqual(root.attrib["viewBox"], "0 0 1000 760")


if __name__ == "__main__":
    unittest.main()
