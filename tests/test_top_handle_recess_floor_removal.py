from __future__ import annotations

import ast
from pathlib import Path
import unittest


class TopHandleRecessFloorRemovalTest(unittest.TestCase):
    def test_top_handle_recess_floor_is_not_generated(self) -> None:
        script = Path(__file__).resolve().parents[1] / "scripts" / "generate_macintosh_case.py"
        source = script.read_text(encoding="utf-8")
        tree = ast.parse(source)

        generated_names = {
            node.args[1].value
            for node in ast.walk(tree)
            if isinstance(node, ast.Call)
            and isinstance(node.func, ast.Name)
            and node.func.id == "add_shape"
            and len(node.args) >= 2
            and isinstance(node.args[1], ast.Constant)
            and isinstance(node.args[1].value, str)
        }

        self.assertNotIn("top_handle_recess_floor", generated_names)
        self.assertNotIn('"top_handle_recess_floor"', source)
        self.assertNotIn("顶部提手凹槽底面", source)

    def test_top_handle_recess_is_narrower_deeper_and_sealed_by_shell(self) -> None:
        script = Path(__file__).resolve().parents[1] / "scripts" / "generate_macintosh_case.py"
        source = script.read_text(encoding="utf-8")

        self.assertIn("top_handle_recess_base_width: float = 126.0", source)
        self.assertIn("top_handle_recess_base_depth: float = 34.0", source)
        self.assertIn("top_handle_recess_depth_scale: float = 1.5", source)
        self.assertIn("top_handle_recess_floor_thickness: float = 3.0", source)
        self.assertIn("def top_handle_recess_width() -> float:", source)
        self.assertIn("return P.body_width * 3.0 / 7.0", source)
        self.assertIn("return P.top_handle_recess_base_depth * P.top_handle_recess_depth_scale", source)
        self.assertIn("inner_top_z = top_handle_recess_bottom_z() - P.top_handle_recess_floor_thickness", source)
        self.assertIn("(P.body_depth - 3, top_handle_recess_bottom_z())", source)
        self.assertIn("handle_width = top_handle_recess_width()", source)
        self.assertIn("handle_depth = top_handle_recess_depth()", source)


if __name__ == "__main__":
    unittest.main()
