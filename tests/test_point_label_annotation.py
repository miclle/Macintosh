from __future__ import annotations

import csv
from pathlib import Path
import unittest


class PointLabelAnnotationTest(unittest.TestCase):
    def test_point_label_script_defaults_to_front_case_review_copy(self) -> None:
        script = Path(__file__).resolve().parents[1] / "scripts" / "annotate_point_labels.py"
        source = script.read_text(encoding="utf-8")

        self.assertIn('default="models/macintosh_ipad_lcd_case_front_point_labels.FCStd"', source)
        self.assertIn('default="exports/front_case_shell_point_labels.csv"', source)
        self.assertIn('"front_case_shell"', source)
        self.assertIn('"rear_case_shell"', source)
        self.assertNotIn('"removable_bottom_plate"', source)
        self.assertIn('"lcd_dark_glass_visual"', source)
        self.assertIn('default="P"', source)

    def test_point_label_script_labels_component_corners_without_full_shell_clutter(self) -> None:
        script = Path(__file__).resolve().parents[1] / "scripts" / "annotate_point_labels.py"
        source = script.read_text(encoding="utf-8")

        self.assertIn("def collect_key_points(shape, tolerance: float, object_name: str)", source)
        self.assertIn("def collect_prominent_key_points(shape, tolerance: float, object_name: str, min_axis_count: int)", source)
        self.assertIn("def merge_chamfer_points(points: list[dict[str, object]], tolerance: float, max_distance: float)", source)
        self.assertIn("def looks_like_chamfer_pair(a: App.Vector, b: App.Vector, tolerance: float, max_distance: float)", source)
        self.assertIn("def collect_bounding_box_points(shape, object_name: str)", source)
        self.assertIn("import model_review_cleanup", source)
        self.assertIn("model_review_cleanup.redundant_review_faces", source)
        self.assertIn("model_review_cleanup.review_shape_without_redundant_faces", source)
        self.assertIn("def redundant_review_faces(object_name: str, shape, tolerance: float)", source)
        self.assertIn("def review_shape_without_redundant_faces(object_name: str, shape, tolerance: float)", source)
        self.assertIn("return shape.removeShape(faces)", source)
        self.assertIn("front_inner_left_x = -P.body_width / 2.0 + P.wall", source)
        self.assertIn("front_inner_right_x = P.body_width / 2.0 - P.wall", source)
        self.assertIn("front_lower_bottom_floor_z = 0.0", source)
        self.assertIn("front_lower_inner_floor_z = 14.0", source)
        self.assertIn("front_lower_inner_back_y = -7.0", source)
        self.assertIn("front_lower_side_remnant_min_z = 39.0", source)
        self.assertIn("rear_inner_floor_z = 14.0", source)
        self.assertIn("rear_lower_plate_rim_floor_z = 0.0", source)
        self.assertIn("rear_plate_baffle_top_z = 14.0", source)
        self.assertIn("rear_plate_corner_post_min_area = 20.0", source)
        self.assertIn("rear_plate_corner_post_max_area = 25.0", source)
        self.assertIn("rear_front_bottom_baffle_max_z = 58.0", source)
        self.assertIn("rear_front_lower_strip_min_z = 58.0", source)
        self.assertIn("rear_front_lower_horizontal_z = 58.0", source)
        self.assertIn("rear_upper_front_strip_min_z = inner_top_z", source)
        self.assertIn("FULL_CORNER_OBJECTS = {", source)
        self.assertIn('    "rear_case_shell",', source)
        self.assertIn("target.Name in FULL_CORNER_OBJECTS", source)
        self.assertIn("target.Name in SHELL_OBJECTS", source)
        self.assertIn("target.Name in BOUNDING_BOX_OBJECTS", source)
        self.assertIn("for vertex in face.Vertexes:", source)
        self.assertIn('"adjacent_faces"', source)
        self.assertIn("vertex_key(point, tolerance)", source)
        self.assertIn('parser.add_argument("--objects", default=",".join(DEFAULT_OBJECTS))', source)
        self.assertIn('parser.add_argument("--shell-min-axis-count", type=int, default=6)', source)
        self.assertIn('parser.add_argument("--chamfer-merge-distance", type=float, default=3.25)', source)

    def test_chamfer_merge_only_targets_close_multi_axis_pairs(self) -> None:
        script = Path(__file__).resolve().parents[1] / "scripts" / "annotate_point_labels.py"
        source = script.read_text(encoding="utf-8")

        self.assertIn("return changed_axes >= 2", source)
        self.assertIn('\"source\": f\"chamfer_merge:{count}\"', source)

    def test_point_marker_stays_on_actual_vertex(self) -> None:
        script = Path(__file__).resolve().parents[1] / "scripts" / "annotate_point_labels.py"
        source = script.read_text(encoding="utf-8")

        self.assertIn("marker.Shape = Part.makeSphere(marker_radius, point)", source)
        self.assertIn("text_point = point + scaled(direction, marker_radius * 6.5)", source)
        self.assertNotIn("marker.Shape = Part.makeSphere(marker_radius, label_point)", source)

    def test_point_label_csv_uses_lf_line_endings(self) -> None:
        script = Path(__file__).resolve().parents[1] / "scripts" / "annotate_point_labels.py"
        source = script.read_text(encoding="utf-8")

        self.assertIn('csv.writer(handle, lineterminator="\\n")', source)

    def test_rear_inner_top_face_corner_points_are_removed(self) -> None:
        labels_path = Path(__file__).resolve().parents[1] / "exports" / "front_case_shell_point_labels.csv"
        with labels_path.open(encoding="utf-8", newline="") as handle:
            rows = list(csv.DictReader(handle))

        actual_points = {
            (round(float(row["x"]), 6), round(float(row["y"]), 6), round(float(row["z"]), 6))
            for row in rows
            if row["object"] == "rear_case_shell"
        }
        removed_face_points = {
            (-112.0, 37.329296, 221.0),
            (112.0, 37.329296, 221.0),
            (-112.0, 212.0, 221.0),
            (112.0, 212.0, 221.0),
        }
        removed_front_edge_points = {
            (-112.0, 37.329296, 221.0),
            (112.0, 37.329296, 221.0),
        }

        self.assertFalse(removed_face_points.issubset(actual_points))
        self.assertTrue(removed_front_edge_points.isdisjoint(actual_points))

    def test_selected_review_face_corner_points_are_removed(self) -> None:
        labels_path = Path(__file__).resolve().parents[1] / "exports" / "front_case_shell_point_labels.csv"
        with labels_path.open(encoding="utf-8", newline="") as handle:
            rows = list(csv.DictReader(handle))

        actual_points_by_object = {}
        for row in rows:
            actual_points_by_object.setdefault(row["object"], set()).add(
                (round(float(row["x"]), 6), round(float(row["y"]), 6), round(float(row["z"]), 6))
            )

        front_left_inner_side_points = {
            (-112.0, -26.595841, 42.594477),
            (-112.0, 25.791675, 257.197210),
        }
        front_right_inner_side_points = {
            (112.0, -26.595841, 42.594477),
            (112.0, 25.791675, 257.197210),
        }
        rear_inner_back_wall_points = {
            (-112.0, 212.0, 14.0),
            (112.0, 212.0, 14.0),
            (-112.0, 212.0, 221.0),
            (112.0, 212.0, 221.0),
        }
        rear_right_inner_side_points = {
            (112.0, 1.333333, 14.0),
            (112.0, 212.0, 14.0),
            (112.0, 212.0, 221.0),
            (112.0, 21.347217, 257.197210),
        }
        rear_left_inner_side_points = {
            (-112.0, 1.333333, 14.0),
            (-112.0, 212.0, 14.0),
            (-112.0, 212.0, 221.0),
            (-112.0, 21.347217, 257.197210),
        }
        rear_front_inner_strip_points = {
            (-112.0, 18.0, 58.0),
            (-112.0, 18.0, 63.575516),
            (112.0, 18.0, 58.0),
            (112.0, 18.0, 63.575516),
        }
        rear_upper_front_sloped_panel_unique_points = {
            (-111.0, 38.329296, 221.0),
            (111.0, 38.329296, 221.0),
        }
        rear_upper_front_cap_panel_unique_points = {
            (-111.0, 42.536387, 255.264002),
            (111.0, 42.536387, 255.264002),
        }

        self.assertTrue(front_left_inner_side_points.isdisjoint(actual_points_by_object["front_case_shell"]))
        self.assertTrue(front_right_inner_side_points.isdisjoint(actual_points_by_object["front_case_shell"]))
        self.assertTrue(rear_inner_back_wall_points.isdisjoint(actual_points_by_object["rear_case_shell"]))
        self.assertTrue(rear_right_inner_side_points.isdisjoint(actual_points_by_object["rear_case_shell"]))
        self.assertTrue(rear_left_inner_side_points.isdisjoint(actual_points_by_object["rear_case_shell"]))
        self.assertTrue(rear_front_inner_strip_points.isdisjoint(actual_points_by_object["rear_case_shell"]))
        self.assertTrue(rear_upper_front_sloped_panel_unique_points.isdisjoint(actual_points_by_object["rear_case_shell"]))
        self.assertTrue(rear_upper_front_cap_panel_unique_points.isdisjoint(actual_points_by_object["rear_case_shell"]))

        cleanup_script = Path(__file__).resolve().parents[1] / "scripts" / "model_review_cleanup.py"
        cleanup_source = cleanup_script.read_text(encoding="utf-8")
        self.assertIn("rear_front_left_lower_horizontal_min_x = -params.body_width / 2.0", cleanup_source)
        self.assertIn("rear_front_left_lower_horizontal_max_x = inner_left_x", cleanup_source)
        self.assertIn("rear_front_right_lower_horizontal_min_x = inner_right_x", cleanup_source)
        self.assertIn("rear_front_right_lower_horizontal_max_x = params.body_width / 2.0", cleanup_source)
        self.assertIn("front_lower_left_horizontal_min_x = -params.body_width / 2.0", cleanup_source)
        self.assertIn("front_lower_right_horizontal_min_x = front_inner_right_x", cleanup_source)
        self.assertIn("front_upper_sloped_wall_min_y = 1.0", cleanup_source)
        self.assertIn("front_upper_inner_hanging_strip_min_y = 0.0", cleanup_source)
        self.assertIn("front_upper_inner_hanging_strip_max_z = 261.0", cleanup_source)
        self.assertIn("front_lower_slope_hanging_strip_min_y = -26.0", cleanup_source)
        self.assertIn("front_lower_slope_hanging_strip_max_z = 46.0", cleanup_source)
        self.assertIn("front_lcd_rear_lower_internal_strip_min_y = -22.4", cleanup_source)
        self.assertIn("front_lcd_rear_lower_internal_strip_max_z = 93.0", cleanup_source)
        self.assertIn("rear_upper_front_sloped_wall_min_y = 1.0", cleanup_source)
        self.assertIn("rear_upper_front_sloped_wall_max_z = 262.0", cleanup_source)
        self.assertIn("rear_upper_front_sloped_panel_min_y = 38.0", cleanup_source)
        self.assertIn("rear_upper_front_sloped_panel_max_z = 256.0", cleanup_source)
        self.assertIn("rear_upper_front_cap_panel_min_y = 25.0", cleanup_source)
        self.assertIn("rear_upper_front_cap_panel_max_z = 258.0", cleanup_source)
        self.assertIn("front_lower_inner_floor_back_y = -6.0", cleanup_source)
        self.assertIn("front_lower_inner_floor_front_y = 18.0", cleanup_source)
        self.assertIn("front_lower_inner_back_wall_y = -6.0", cleanup_source)
        self.assertIn("front_lower_inner_left_wall_x = front_inner_left_x", cleanup_source)
        self.assertIn("front_lower_inner_right_wall_x = front_inner_right_x", cleanup_source)
        self.assertIn("front_lower_inner_upper_wall_min_z = 39.0", cleanup_source)
        self.assertIn("front_lower_inner_upper_wall_max_z = 58.0", cleanup_source)

    def test_front_lower_shell_closure_faces_are_not_hidden(self) -> None:
        script = Path(__file__).resolve().parents[1] / "scripts" / "model_review_cleanup.py"
        source = script.read_text(encoding="utf-8")

        self.assertNotIn("and bbox.YMin <= -8.0 + tolerance", source)
        self.assertNotIn("and abs(bbox.YMin - front_lower_outer_back_y) <= tolerance", source)

    def test_front_rear_lower_strip_is_hidden(self) -> None:
        script = Path(__file__).resolve().parents[1] / "scripts" / "model_review_cleanup.py"
        source = script.read_text(encoding="utf-8")

        self.assertIn("and abs(bbox.YMin - front_lower_front_y) <= tolerance", source)
        self.assertIn("and abs(bbox.YMax - front_lower_front_y) <= tolerance", source)
        self.assertIn("and abs(bbox.ZMin) <= tolerance", source)
        self.assertIn("and bbox.ZMax >= 58.0 - tolerance", source)

    def test_front_upper_rear_side_triangles_are_hidden_without_side_faces(self) -> None:
        script = Path(__file__).resolve().parents[1] / "scripts" / "model_review_cleanup.py"
        source = script.read_text(encoding="utf-8")

        self.assertIn("40.0 <= face.Area <= 50.0", source)
        self.assertIn("and bbox.ZMin >= 190.0 - tolerance", source)
        self.assertIn("and abs(bbox.ZMax - 221.0) <= tolerance", source)
        self.assertNotIn("face.Area > 2000.0\\n            and abs(bbox.XMin - front_inner_left_x)", source)

    def test_rear_bottom_floor_is_not_hidden(self) -> None:
        script = Path(__file__).resolve().parents[1] / "scripts" / "model_review_cleanup.py"
        source = script.read_text(encoding="utf-8")

        self.assertNotIn("face.Area > 10000.0", source)
        self.assertNotIn("rear_lower_plate_rim_back_y - tolerance", source)

    def test_front_rear_side_line_points_are_not_labeled(self) -> None:
        script = Path(__file__).resolve().parents[1] / "scripts" / "annotate_point_labels.py"
        source = script.read_text(encoding="utf-8")

        self.assertIn("def front_rear_side_line_point_keys(tolerance: float)", source)
        self.assertIn("193.739107", source)
        self.assertIn("(18.0, 221.0)", source)
        self.assertIn("redundant_point_keys.update(front_rear_side_line_point_keys(tolerance))", source)


if __name__ == "__main__":
    unittest.main()
