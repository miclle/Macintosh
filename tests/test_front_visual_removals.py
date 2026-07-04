from __future__ import annotations

import ast
from pathlib import Path
import unittest


REMOVED_FRONT_FEATURES = {
    "front_io_recess_shadow",
    "front_usb_a_left",
    "front_usb_a_right",
    "front_sd_slot",
    "front_usb_c_slot",
    "front_small_status_slit",
    "front_badge_white_backing",
    "lower_panel_small_led",
    "lower_panel_round_button",
}

REMOVED_FRONT_FEATURE_PREFIXES = (
    "front_rainbow_badge_stripe_",
)


class FrontVisualRemovalTest(unittest.TestCase):
    def test_removed_front_visuals_are_not_generated(self) -> None:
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

        self.assertTrue(generated_names.isdisjoint(REMOVED_FRONT_FEATURES))
        for feature_prefix in REMOVED_FRONT_FEATURE_PREFIXES:
            self.assertNotIn(f'add_shape(doc, f"{feature_prefix}', source)

    def test_front_io_recess_is_not_cut_from_shell(self) -> None:
        script = Path(__file__).resolve().parents[1] / "scripts" / "generate_macintosh_case.py"
        source = script.read_text(encoding="utf-8")

        self.assertNotIn("io_cut = slanted_box", source)
        self.assertNotIn("shell.cut(io_cut)", source)
        self.assertNotIn("for cutter in (io_cut, handle_cut):", source)

    def test_removed_front_visuals_are_not_labeled_by_default(self) -> None:
        script = Path(__file__).resolve().parents[1] / "scripts" / "annotate_point_labels.py"
        source = script.read_text(encoding="utf-8")

        for feature in REMOVED_FRONT_FEATURES:
            self.assertNotIn(f'"{feature}"', source)
        for feature_prefix in REMOVED_FRONT_FEATURE_PREFIXES:
            self.assertNotIn(f'"{feature_prefix}', source)


if __name__ == "__main__":
    unittest.main()
