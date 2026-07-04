"""Create a review copy with numbered key-point labels for a model object."""

from __future__ import annotations

import argparse
from collections import Counter
import csv
import os
import sys

import Draft
import FreeCAD as App
import Part

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from generate_macintosh_case import P, capture_gui_metadata, restore_gui_metadata, top_handle_recess_bottom_z


DEFAULT_OBJECTS = [
    "front_case_shell",
    "rear_case_shell",
    "removable_bottom_plate",
    "lcd_dark_glass_visual",
    "front_io_recess_shadow",
    "front_usb_a_left",
    "front_usb_a_right",
    "front_sd_slot",
    "front_usb_c_slot",
    "front_small_status_slit",
    "front_badge_white_backing",
    "front_rainbow_badge_stripe_1",
    "front_rainbow_badge_stripe_2",
    "front_rainbow_badge_stripe_3",
    "front_rainbow_badge_stripe_4",
    "front_rainbow_badge_stripe_5",
]

SHELL_OBJECTS = {
    "front_case_shell",
}

FULL_CORNER_OBJECTS = {
    "rear_case_shell",
}

BOUNDING_BOX_OBJECTS = {
    "removable_bottom_plate",
}


def scaled(vector: App.Vector, factor: float) -> App.Vector:
    return App.Vector(vector.x * factor, vector.y * factor, vector.z * factor)


def vertex_key(point: App.Vector, tolerance: float) -> tuple[int, int, int]:
    return (
        round(point.x / tolerance),
        round(point.y / tolerance),
        round(point.z / tolerance),
    )


def offset_direction(point: App.Vector, shape) -> App.Vector:
    center = shape.BoundBox.Center
    direction = point - center
    if direction.Length <= 0:
        return App.Vector(0, -1, 0)
    direction.normalize()
    return direction


def add_point_label(doc, label: str, point: App.Vector, direction: App.Vector, text_height: float, marker_radius: float) -> list[str]:
    text_point = point + scaled(direction, marker_radius * 6.5)

    marker = doc.addObject("Part::Feature", f"{label}_marker")
    marker.Label = f"{label} marker"
    marker.Shape = Part.makeSphere(marker_radius, point)

    text = Draft.make_text(
        label,
        placement=App.Placement(text_point, App.Rotation()),
        screen=True,
        height=text_height,
    )
    text.Label = label
    return [marker.Name, text.Name]


def collect_key_points(shape, tolerance: float, object_name: str) -> list[dict[str, object]]:
    points: dict[tuple[int, int, int], dict[str, object]] = {}

    for face_index, face in enumerate(shape.Faces, start=1):
        for vertex in face.Vertexes:
            point = vertex.Point
            key = vertex_key(point, tolerance)
            if key not in points:
                points[key] = {
                    "point": App.Vector(point.x, point.y, point.z),
                    "object": object_name,
                    "faces": set(),
                }
            points[key]["faces"].add(face_index)

    return sorted(
        points.values(),
        key=lambda item: (
            item["point"].z,
            item["point"].y,
            item["point"].x,
        ),
    )


def collect_prominent_key_points(shape, tolerance: float, object_name: str, min_axis_count: int) -> list[dict[str, object]]:
    points = collect_key_points(shape, tolerance, object_name)

    def rounded(value: float) -> int:
        return round(value / tolerance)

    x_counts = Counter(rounded(item["point"].x) for item in points)
    y_counts = Counter(rounded(item["point"].y) for item in points)
    z_counts = Counter(rounded(item["point"].z) for item in points)

    filtered = []
    for item in points:
        point = item["point"]
        prominent_axes = sum(
            [
                x_counts[rounded(point.x)] >= min_axis_count,
                y_counts[rounded(point.y)] >= min_axis_count,
                z_counts[rounded(point.z)] >= min_axis_count,
            ]
        )
        if prominent_axes >= 2:
            filtered.append(item)
    return filtered


def redundant_review_faces(object_name: str, shape, tolerance: float):
    inner_top_z = top_handle_recess_bottom_z() - P.top_handle_recess_floor_thickness
    inner_left_x = -P.body_width / 2.0 + P.wall
    inner_right_x = P.body_width / 2.0 - P.wall
    rear_inner_y = P.body_depth - 16.0
    rear_front_inner_y = 18.0
    rear_inner_floor_z = 14.0
    rear_lower_plate_rim_floor_z = 0.0
    rear_lower_plate_rim_back_y = P.body_depth - 5.0
    rear_plate_baffle_top_z = 14.0
    rear_plate_baffle_left_x = -94.0
    rear_plate_baffle_right_x = 94.0
    rear_plate_baffle_inner_left_x = -93.0
    rear_plate_baffle_inner_right_x = 93.0
    rear_plate_baffle_front_y = 24.0
    rear_plate_baffle_side_front_y = 25.0
    rear_plate_baffle_back_y = 198.0
    rear_plate_corner_post_min_area = 20.0
    rear_plate_corner_post_max_area = 25.0
    rear_front_bottom_baffle_max_z = 58.0
    rear_front_lower_strip_min_z = 58.0
    rear_front_lower_strip_max_z = 64.0
    rear_front_lower_horizontal_z = 58.0
    rear_upper_front_strip_min_z = inner_top_z
    rear_upper_front_strip_max_z = P.body_height + 1.0
    front_inner_left_x = -P.body_width / 2.0 + P.wall
    front_inner_right_x = P.body_width / 2.0 - P.wall
    front_lower_bottom_floor_z = 0.0
    front_lower_inner_floor_z = 14.0
    front_lower_inner_back_y = -7.0
    front_lower_side_remnant_min_z = 39.0
    front_lower_side_remnant_max_y = 17.5
    front_lower_front_y = 18.0
    front_lower_outer_back_y = -10.0
    faces = []
    for face in shape.Faces:
        bbox = face.BoundBox
        if object_name == "rear_case_shell" and (
            face.Area > (inner_right_x - inner_left_x) * 100.0
            and abs(bbox.ZMin - inner_top_z) <= tolerance
            and abs(bbox.ZMax - inner_top_z) <= tolerance
            and bbox.XMin <= inner_left_x + tolerance
            and bbox.XMax >= inner_right_x - tolerance
            and bbox.YMin > P.wall
            and abs(bbox.YMax - rear_inner_y) <= tolerance
        ):
            faces.append(face)
        elif object_name == "rear_case_shell" and (
            face.Area > (inner_right_x - inner_left_x) * 100.0
            and abs(bbox.YMin - rear_inner_y) <= tolerance
            and abs(bbox.YMax - rear_inner_y) <= tolerance
            and bbox.XMin <= inner_left_x + tolerance
            and bbox.XMax >= inner_right_x - tolerance
            and bbox.ZMin <= 14.0 + tolerance
            and bbox.ZMax >= inner_top_z - tolerance
        ):
            faces.append(face)
        elif object_name == "rear_case_shell" and (
            face.Area > 30000.0
            and abs(bbox.XMin - inner_right_x) <= tolerance
            and abs(bbox.XMax - inner_right_x) <= tolerance
            and bbox.YMin <= P.wall
            and bbox.YMax >= rear_inner_y - tolerance
            and bbox.ZMin <= 14.0 + tolerance
            and bbox.ZMax >= inner_top_z - tolerance
        ):
            faces.append(face)
        elif object_name == "rear_case_shell" and (
            face.Area > 30000.0
            and abs(bbox.XMin - inner_left_x) <= tolerance
            and abs(bbox.XMax - inner_left_x) <= tolerance
            and bbox.YMin <= P.wall
            and bbox.YMax >= rear_inner_y - tolerance
            and bbox.ZMin <= 14.0 + tolerance
            and bbox.ZMax >= inner_top_z - tolerance
        ):
            faces.append(face)
        elif object_name == "rear_case_shell" and (
            face.Area > 1000.0
            and bbox.XMin <= inner_left_x + tolerance
            and bbox.XMax >= inner_right_x - tolerance
            and bbox.YMin >= rear_front_inner_y - 1.0
            and bbox.YMax <= rear_front_inner_y + tolerance
            and bbox.ZMin >= rear_front_lower_strip_min_z - tolerance
            and bbox.ZMax <= rear_front_lower_strip_max_z + tolerance
        ):
            faces.append(face)
        elif object_name == "rear_case_shell" and (
            face.Area > 200.0
            and bbox.XMin <= -P.body_width / 2.0 + tolerance
            and bbox.XMax >= P.body_width / 2.0 - tolerance
            and bbox.YMin <= P.wall / 2.0
            and bbox.YMax >= rear_front_inner_y - tolerance
            and abs(bbox.ZMin - rear_front_lower_horizontal_z) <= tolerance
            and abs(bbox.ZMax - rear_front_lower_horizontal_z) <= tolerance
        ):
            faces.append(face)
        elif object_name == "rear_case_shell" and (
            face.Area > 3000.0
            and bbox.XMin <= -P.body_width / 2.0 + tolerance
            and bbox.XMax >= P.body_width / 2.0 - tolerance
            and abs(bbox.YMin - rear_front_inner_y) <= tolerance
            and abs(bbox.YMax - rear_front_inner_y) <= tolerance
            and abs(bbox.ZMin - rear_lower_plate_rim_floor_z) <= tolerance
            and abs(bbox.ZMax - rear_front_bottom_baffle_max_z) <= tolerance
        ):
            faces.append(face)
        elif object_name == "rear_case_shell" and (
            face.Area > 10000.0
            and bbox.XMin <= -P.body_width / 2.0 + P.wall + tolerance
            and bbox.XMax >= P.body_width / 2.0 - P.wall - tolerance
            and bbox.YMin <= rear_front_inner_y + tolerance
            and bbox.YMax >= rear_lower_plate_rim_back_y - tolerance
            and abs(bbox.ZMin - rear_lower_plate_rim_floor_z) <= tolerance
            and abs(bbox.ZMax - rear_lower_plate_rim_floor_z) <= tolerance
        ):
            faces.append(face)
        elif object_name == "rear_case_shell" and (
            face.Area > 2000.0
            and bbox.ZMin <= rear_lower_plate_rim_floor_z + tolerance
            and bbox.ZMax >= rear_plate_baffle_top_z - tolerance
            and (
                (
                    abs(bbox.XMin - rear_plate_baffle_left_x) <= tolerance
                    and abs(bbox.XMax - rear_plate_baffle_left_x) <= tolerance
                    and bbox.YMin <= rear_plate_baffle_side_front_y + tolerance
                    and bbox.YMax >= rear_plate_baffle_back_y - P.wall / 3.0 - tolerance
                )
                or (
                    abs(bbox.XMin - rear_plate_baffle_right_x) <= tolerance
                    and abs(bbox.XMax - rear_plate_baffle_right_x) <= tolerance
                    and bbox.YMin <= rear_plate_baffle_side_front_y + tolerance
                    and bbox.YMax >= rear_plate_baffle_back_y - P.wall / 3.0 - tolerance
                )
                or (
                    abs(bbox.YMin - rear_plate_baffle_front_y) <= tolerance
                    and abs(bbox.YMax - rear_plate_baffle_front_y) <= tolerance
                    and bbox.XMin <= rear_plate_baffle_inner_left_x + tolerance
                    and bbox.XMax >= rear_plate_baffle_inner_right_x - tolerance
                )
                or (
                    abs(bbox.YMin - rear_plate_baffle_back_y) <= tolerance
                    and abs(bbox.YMax - rear_plate_baffle_back_y) <= tolerance
                    and bbox.XMin <= rear_plate_baffle_inner_left_x + tolerance
                    and bbox.XMax >= rear_plate_baffle_inner_right_x - tolerance
                )
            )
        ):
            faces.append(face)
        elif object_name == "rear_case_shell" and (
            rear_plate_corner_post_min_area <= face.Area <= rear_plate_corner_post_max_area
            and abs(bbox.ZMin - rear_lower_plate_rim_floor_z) <= tolerance
            and abs(bbox.ZMax - rear_plate_baffle_top_z) <= tolerance
            and (
                (
                    abs(bbox.XMin - rear_plate_baffle_left_x) <= tolerance
                    and abs(bbox.XMax - rear_plate_baffle_inner_left_x) <= tolerance
                )
                or (
                    abs(bbox.XMin - rear_plate_baffle_inner_right_x) <= tolerance
                    and abs(bbox.XMax - rear_plate_baffle_right_x) <= tolerance
                )
            )
            and (
                (
                    abs(bbox.YMin - rear_plate_baffle_front_y) <= tolerance
                    and abs(bbox.YMax - rear_plate_baffle_side_front_y) <= tolerance
                )
                or (
                    abs(bbox.YMin - (rear_plate_baffle_back_y - 1.0)) <= tolerance
                    and abs(bbox.YMax - rear_plate_baffle_back_y) <= tolerance
                )
            )
        ):
            faces.append(face)
        elif object_name == "rear_case_shell" and (
            face.Area > (inner_right_x - inner_left_x) * 40.0
            and bbox.XMin <= inner_left_x + tolerance
            and bbox.XMax >= inner_right_x - tolerance
            and bbox.YMin <= rear_front_inner_y + tolerance
            and bbox.YMax >= rear_inner_y - tolerance
            and abs(bbox.ZMin - rear_inner_floor_z) <= tolerance
            and abs(bbox.ZMax - rear_inner_floor_z) <= tolerance
        ):
            faces.append(face)
        elif object_name == "rear_case_shell" and (
            face.Area > 3000.0
            and bbox.XMin <= inner_left_x + tolerance
            and bbox.XMax >= inner_right_x - tolerance
            and bbox.YMin >= 25.0
            and bbox.YMax <= 42.0
            and bbox.ZMin >= rear_upper_front_strip_min_z - tolerance
            and bbox.ZMax <= rear_upper_front_strip_max_z + tolerance
        ):
            faces.append(face)
        elif object_name == "front_case_shell" and (
            face.Area > 1000.0
            and bbox.XMin <= -P.body_width / 2.0 + P.wall + tolerance
            and bbox.XMax >= P.body_width / 2.0 - P.wall - tolerance
            and bbox.YMin <= -8.0 + tolerance
            and bbox.YMax >= front_lower_front_y - tolerance
            and abs(bbox.ZMin - front_lower_bottom_floor_z) <= tolerance
            and abs(bbox.ZMax - front_lower_bottom_floor_z) <= tolerance
        ):
            faces.append(face)
        elif object_name == "front_case_shell" and (
            face.Area > 50.0
            and bbox.YMin <= front_lower_front_y + tolerance
            and bbox.YMax >= -8.0 - tolerance
            and bbox.ZMin <= front_lower_bottom_floor_z + tolerance
            and bbox.ZMax <= P.wall + tolerance
            and (
                bbox.XMax <= -P.body_width / 2.0 + P.wall + tolerance
                or bbox.XMin >= P.body_width / 2.0 - P.wall - tolerance
            )
        ):
            faces.append(face)
        elif object_name == "front_case_shell" and (
            face.Area > 1000.0
            and bbox.XMin <= -P.body_width / 2.0 + tolerance
            and bbox.XMax >= P.body_width / 2.0 - tolerance
            and abs(bbox.YMin - front_lower_front_y) <= tolerance
            and abs(bbox.YMax - front_lower_front_y) <= tolerance
            and bbox.ZMin <= front_lower_bottom_floor_z + tolerance
            and bbox.ZMax >= 58.0 - tolerance
        ):
            faces.append(face)
        elif object_name == "front_case_shell" and (
            face.Area > 500.0
            and bbox.XMin <= -P.body_width / 2.0 + P.wall + tolerance
            and bbox.XMax >= P.body_width / 2.0 - P.wall - tolerance
            and abs(bbox.YMin - front_lower_outer_back_y) <= tolerance
            and abs(bbox.YMax - front_lower_outer_back_y) <= tolerance
            and bbox.ZMin <= P.wall + tolerance
            and bbox.ZMax >= 40.0 - tolerance
        ):
            faces.append(face)
        elif object_name == "front_case_shell" and (
            face.Area > 1000.0
            and bbox.XMin <= front_inner_left_x + tolerance
            and bbox.XMax >= front_inner_right_x - tolerance
            and bbox.YMin <= front_lower_inner_back_y + tolerance
            and bbox.YMax >= front_lower_front_y - tolerance
            and abs(bbox.ZMin - front_lower_inner_floor_z) <= tolerance
            and abs(bbox.ZMax - front_lower_inner_floor_z) <= tolerance
        ):
            faces.append(face)
        elif object_name == "front_case_shell" and (
            face.Area > 300.0
            and bbox.YMin <= front_lower_inner_back_y + tolerance
            and bbox.YMax >= front_lower_front_y - tolerance
            and bbox.ZMin <= front_lower_inner_floor_z + tolerance
            and bbox.ZMax >= 58.0 - tolerance
            and (
                abs(bbox.XMin - front_inner_left_x) <= tolerance
                or abs(bbox.XMax - front_inner_right_x) <= tolerance
            )
        ):
            faces.append(face)
        elif object_name == "front_case_shell" and (
            face.Area > 300.0
            and bbox.YMin <= front_lower_inner_back_y + tolerance
            and bbox.YMax <= front_lower_side_remnant_max_y + tolerance
            and bbox.ZMin >= front_lower_side_remnant_min_z - tolerance
            and bbox.ZMax >= 58.0 - tolerance
            and (
                abs(bbox.XMin - front_inner_left_x) <= tolerance
                or abs(bbox.XMax - front_inner_right_x) <= tolerance
            )
        ):
            faces.append(face)
        elif object_name == "front_case_shell" and (
            face.Area > 1000.0
            and bbox.XMin <= front_inner_left_x + tolerance
            and bbox.XMax >= front_inner_right_x - tolerance
            and abs(bbox.YMin - front_lower_inner_back_y) <= tolerance
            and abs(bbox.YMax - front_lower_inner_back_y) <= tolerance
            and bbox.ZMin <= front_lower_inner_floor_z + tolerance
            and bbox.ZMax >= 40.0 - tolerance
        ):
            faces.append(face)
        elif object_name == "front_case_shell" and (
            face.Area > 5000.0
            and abs(bbox.XMin - front_inner_left_x) <= tolerance
            and abs(bbox.XMax - front_inner_left_x) <= tolerance
            and bbox.YMin < -20.0
            and bbox.YMax > 20.0
            and bbox.ZMin > 40.0
            and bbox.ZMax > 250.0
        ):
            faces.append(face)
        elif object_name == "front_case_shell" and (
            face.Area > 5000.0
            and abs(bbox.XMin - front_inner_right_x) <= tolerance
            and abs(bbox.XMax - front_inner_right_x) <= tolerance
            and bbox.YMin < -20.0
            and bbox.YMax > 20.0
            and bbox.ZMin > 40.0
            and bbox.ZMax > 250.0
        ):
            faces.append(face)
    return faces


def review_shape_without_redundant_faces(object_name: str, shape, tolerance: float):
    faces = redundant_review_faces(object_name, shape, tolerance)
    if not faces:
        return shape
    try:
        return shape.removeShape(faces)
    except Exception:
        return shape


def redundant_review_point_keys(object_name: str, shape, tolerance: float) -> set[tuple[int, int, int]]:
    keys = set()
    for face in redundant_review_faces(object_name, shape, tolerance):
        for vertex in face.Vertexes:
            keys.add(vertex_key(vertex.Point, tolerance))
    return keys


def remove_redundant_review_points(
    points: list[dict[str, object]],
    redundant_point_keys: set[tuple[int, int, int]],
    tolerance: float,
) -> list[dict[str, object]]:
    if not redundant_point_keys:
        return points
    return [item for item in points if vertex_key(item["point"], tolerance) not in redundant_point_keys]


def point_distance(a: App.Vector, b: App.Vector) -> float:
    return (a - b).Length


def looks_like_chamfer_pair(a: App.Vector, b: App.Vector, tolerance: float, max_distance: float) -> bool:
    if point_distance(a, b) > max_distance:
        return False
    changed_axes = sum(
        [
            abs(a.x - b.x) > tolerance,
            abs(a.y - b.y) > tolerance,
            abs(a.z - b.z) > tolerance,
        ]
    )
    return changed_axes >= 2


def merge_chamfer_points(points: list[dict[str, object]], tolerance: float, max_distance: float) -> list[dict[str, object]]:
    parents = list(range(len(points)))

    def find(index: int) -> int:
        while parents[index] != index:
            parents[index] = parents[parents[index]]
            index = parents[index]
        return index

    def union(a: int, b: int) -> None:
        root_a = find(a)
        root_b = find(b)
        if root_a != root_b:
            parents[root_b] = root_a

    for left_index, left_item in enumerate(points):
        left_point = left_item["point"]
        for right_index in range(left_index + 1, len(points)):
            right_point = points[right_index]["point"]
            if looks_like_chamfer_pair(left_point, right_point, tolerance, max_distance):
                union(left_index, right_index)

    groups: dict[int, list[dict[str, object]]] = {}
    for index, item in enumerate(points):
        groups.setdefault(find(index), []).append(item)

    merged = []
    for items in groups.values():
        if len(items) == 1:
            merged.append(items[0])
            continue

        count = len(items)
        point = App.Vector(
            sum(item["point"].x for item in items) / count,
            sum(item["point"].y for item in items) / count,
            sum(item["point"].z for item in items) / count,
        )
        faces = set()
        for item in items:
            faces.update(item["faces"])
        merged.append(
            {
                "point": point,
                "object": items[0]["object"],
                "faces": faces,
                "source": f"chamfer_merge:{count}",
            }
        )

    return sorted(
        merged,
        key=lambda item: (
            item["point"].z,
            item["point"].y,
            item["point"].x,
        ),
    )


def collect_bounding_box_points(shape, object_name: str) -> list[dict[str, object]]:
    bbox = shape.BoundBox
    points = []
    for z in (bbox.ZMin, bbox.ZMax):
        for y in (bbox.YMin, bbox.YMax):
            for x in (bbox.XMin, bbox.XMax):
                points.append(
                    {
                        "point": App.Vector(x, y, z),
                        "object": object_name,
                        "faces": set(),
                        "source": "bounding_box",
                    }
                )
    return points


def parse_object_names(object_names: str) -> list[str]:
    return [name.strip() for name in object_names.split(",") if name.strip()]


def annotate_points(
    input_model: str,
    output_model: str,
    csv_path: str,
    object_names: list[str],
    label_prefix: str,
    tolerance: float,
    shell_min_axis_count: int,
    chamfer_merge_distance: float,
) -> None:
    gui_metadata = capture_gui_metadata(input_model)
    doc = App.openDocument(input_model)

    targets = []
    for object_name in object_names:
        target = doc.getObject(object_name)
        if target is None or not hasattr(target, "Shape"):
            raise ValueError(f"Object not found or has no Shape: {object_name}")
        targets.append(target)

    group = doc.addObject("App::DocumentObjectGroup", "front_component_point_labels")
    group.Label = "前视图元件角点编号"

    key_points = []
    for target in targets:
        shape = target.Shape
        redundant_point_keys = redundant_review_point_keys(target.Name, shape, tolerance)
        if redundant_point_keys:
            shape = review_shape_without_redundant_faces(target.Name, shape, tolerance)
            target.Shape = shape

        if target.Name in FULL_CORNER_OBJECTS:
            points = collect_key_points(shape, tolerance, target.Name)
            points = remove_redundant_review_points(points, redundant_point_keys, tolerance)
            key_points.extend(merge_chamfer_points(points, tolerance, chamfer_merge_distance))
        elif target.Name in SHELL_OBJECTS:
            points = collect_prominent_key_points(shape, tolerance, target.Name, shell_min_axis_count)
            points = remove_redundant_review_points(points, redundant_point_keys, tolerance)
            key_points.extend(merge_chamfer_points(points, tolerance, chamfer_merge_distance))
        elif target.Name in BOUNDING_BOX_OBJECTS:
            key_points.extend(collect_bounding_box_points(shape, target.Name))
        else:
            key_points.extend(collect_key_points(shape, tolerance, target.Name))

    os.makedirs(os.path.dirname(csv_path), exist_ok=True)
    with open(csv_path, "w", newline="", encoding="utf-8") as handle:
        writer = csv.writer(handle, lineterminator="\n")
        writer.writerow(
            [
                "label",
                "object",
                "x",
                "y",
                "z",
                "adjacent_faces",
            ]
        )
        for index, item in enumerate(key_points, start=1):
            label = f"{label_prefix}{index:03d}"
            point = item["point"]
            target = doc.getObject(item["object"])
            direction = offset_direction(point, target.Shape)
            names = add_point_label(doc, label, point, direction, text_height=3.0, marker_radius=0.6)
            for name in names:
                group.addObject(doc.getObject(name))

            writer.writerow(
                [
                    label,
                    item["object"],
                    f"{point.x:.6f}",
                    f"{point.y:.6f}",
                    f"{point.z:.6f}",
                    item.get("source", " ".join(f"F{face_index:03d}" for face_index in sorted(item["faces"]))),
                ]
            )

    doc.recompute()
    os.makedirs(os.path.dirname(output_model), exist_ok=True)
    doc.saveAs(output_model)
    restore_gui_metadata(output_model, gui_metadata, {obj.Name for obj in doc.Objects})
    print(f"Saved {output_model}")
    print(f"Saved {csv_path}")
    print(f"Labeled {len(key_points)} component corner points on {', '.join(object_names)}")
    App.closeDocument(doc.Name)


def main(argv: list[str] | None = None) -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--input", default="models/macintosh_ipad_lcd_case.FCStd")
    parser.add_argument("--output", default="models/macintosh_ipad_lcd_case_front_point_labels.FCStd")
    parser.add_argument("--csv", default="exports/front_case_shell_point_labels.csv")
    parser.add_argument("--objects", default=",".join(DEFAULT_OBJECTS))
    parser.add_argument("--prefix", default="P")
    parser.add_argument("--tolerance", type=float, default=0.001)
    parser.add_argument("--shell-min-axis-count", type=int, default=6)
    parser.add_argument("--chamfer-merge-distance", type=float, default=3.25)
    args, _ = parser.parse_known_args(argv)

    annotate_points(
        args.input,
        args.output,
        args.csv,
        parse_object_names(args.objects),
        args.prefix,
        args.tolerance,
        args.shell_min_axis_count,
        args.chamfer_merge_distance,
    )


if __name__ == "__main__":
    main(sys.argv[1:])
