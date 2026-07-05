from __future__ import annotations

import ast
import math
from pathlib import Path
import unittest


class BodyDimensionsTest(unittest.TestCase):
    def _param_values(self, script_name: str = "generate_macintosh_case.py") -> dict[str, float]:
        script = Path(__file__).resolve().parents[1] / "scripts" / script_name
        tree = ast.parse(script.read_text(encoding="utf-8"))
        params = next(node for node in ast.walk(tree) if isinstance(node, ast.ClassDef) and node.name == "Params")
        values: dict[str, float] = {}
        for node in params.body:
            if (
                isinstance(node, ast.AnnAssign)
                and isinstance(node.target, ast.Name)
            ):
                try:
                    value = ast.literal_eval(node.value)
                except ValueError:
                    continue
                if isinstance(value, (int, float)):
                    values[node.target.id] = float(value)
        return values

    def test_body_depth_keeps_projected_side_depth_within_256_mm(self) -> None:
        script = Path(__file__).resolve().parents[1] / "scripts" / "generate_macintosh_case.py"
        source = script.read_text(encoding="utf-8")
        tree = ast.parse(source)

        params = next(node for node in ast.walk(tree) if isinstance(node, ast.ClassDef) and node.name == "Params")
        depth_assignment = next(
            node for node in params.body
            if isinstance(node, ast.AnnAssign)
            and isinstance(node.target, ast.Name)
            and node.target.id == "body_depth"
        )

        self.assertIsInstance(depth_assignment.value, ast.Constant)
        self.assertEqual(depth_assignment.value.value, 220.0)

    def test_shell_wall_is_four_millimeters(self) -> None:
        script = Path(__file__).resolve().parents[1] / "scripts" / "generate_macintosh_case.py"
        tree = ast.parse(script.read_text(encoding="utf-8"))

        params = next(node for node in ast.walk(tree) if isinstance(node, ast.ClassDef) and node.name == "Params")
        wall_assignment = next(
            node for node in params.body
            if isinstance(node, ast.AnnAssign)
            and isinstance(node.target, ast.Name)
            and node.target.id == "wall"
        )

        self.assertIsInstance(wall_assignment.value, ast.Constant)
        self.assertEqual(wall_assignment.value.value, 4.0)

    def test_case_fits_within_256_mm_cube_without_changing_lcd(self) -> None:
        params = self._param_values()
        front_tilt_slope = math.tan(math.radians(abs(params["front_tilt_deg"])))
        front_depth_min = min(-10.0, params["screen_lower_forward_y"] + (params["io_z"] - 8.0 - 58.0) * front_tilt_slope)
        actual_depth = params["body_depth"] - front_depth_min
        visible_height = (
            params["screen_z"]
            + params["lcd_height"]
            + params["screen_flat_frame_width"]
            + params["screen_bezel_slope_width"]
            + 2.0
        )

        self.assertEqual(params["lcd_width"], 210.0)
        self.assertEqual(params["lcd_height"], 160.0)
        self.assertLessEqual(params["body_width"], 256.0)
        self.assertLessEqual(actual_depth, 256.0)
        self.assertLessEqual(visible_height, 256.0)
        self.assertLessEqual(params["body_height"], 256.0)

    def test_svg_dimension_parameters_match_case_size_limit(self) -> None:
        params = self._param_values("generate_svg_drawings.py")
        front_tilt_slope = math.tan(math.radians(abs(params["front_tilt_deg"])))
        front_depth_min = min(-10.0, params["screen_lower_forward_y"] + (params["io_z"] - 8.0 - 58.0) * front_tilt_slope)
        actual_depth = params["body_depth"] - front_depth_min
        visible_height = (
            params["screen_z"]
            + params["lcd_height"]
            + params["screen_flat_frame_width"]
            + params["screen_bezel_slope_width"]
            + 2.0
        )

        self.assertEqual(params["lcd_width"], 210.0)
        self.assertEqual(params["lcd_height"], 160.0)
        self.assertLessEqual(params["body_width"], 256.0)
        self.assertLessEqual(actual_depth, 256.0)
        self.assertLessEqual(visible_height, 256.0)
        self.assertLessEqual(params["body_height"], 256.0)


if __name__ == "__main__":
    unittest.main()
