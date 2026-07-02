"""Create a review copy with numbered face labels for a model object."""

from __future__ import annotations

import argparse
import csv
import os
import sys

import Draft
import FreeCAD as App
import Part

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from generate_macintosh_case import capture_gui_metadata, restore_gui_metadata


def face_normal(face) -> App.Vector:
    u_min, u_max, v_min, v_max = face.ParameterRange
    try:
        normal = face.normalAt((u_min + u_max) / 2.0, (v_min + v_max) / 2.0)
        if normal.Length > 0:
            normal.normalize()
            return normal
    except Exception:
        pass
    return App.Vector(0, -1, 0)


def scaled(vector: App.Vector, factor: float) -> App.Vector:
    return App.Vector(vector.x * factor, vector.y * factor, vector.z * factor)


def add_face_label(doc, label: str, point: App.Vector, normal: App.Vector, text_height: float, marker_radius: float) -> list[str]:
    label_point = point + scaled(normal, marker_radius * 3.0)

    marker = doc.addObject("Part::Feature", f"{label}_marker")
    marker.Label = f"{label} marker"
    marker.Shape = Part.makeSphere(marker_radius, label_point)

    text = Draft.make_text(
        label,
        placement=App.Placement(label_point + scaled(normal, marker_radius * 2.0), App.Rotation()),
        screen=True,
        height=text_height,
    )
    text.Label = label
    return [marker.Name, text.Name]


def annotate_faces(input_model: str, output_model: str, csv_path: str, object_name: str, label_prefix: str) -> None:
    gui_metadata = capture_gui_metadata(input_model)
    doc = App.openDocument(input_model)
    target = doc.getObject(object_name)
    if target is None or not hasattr(target, "Shape"):
        raise ValueError(f"Object not found or has no Shape: {object_name}")

    group = doc.addObject("App::DocumentObjectGroup", f"{object_name}_face_labels")
    group.Label = f"{target.Label} 面编号"

    os.makedirs(os.path.dirname(csv_path), exist_ok=True)
    generated_names: list[str] = []
    with open(csv_path, "w", newline="", encoding="utf-8") as handle:
        writer = csv.writer(handle, lineterminator="\n")
        writer.writerow(
            [
                "label",
                "object",
                "face_index",
                "area",
                "center_x",
                "center_y",
                "center_z",
                "normal_x",
                "normal_y",
                "normal_z",
                "bbox_xmin",
                "bbox_xmax",
                "bbox_ymin",
                "bbox_ymax",
                "bbox_zmin",
                "bbox_zmax",
            ]
        )
        for index, face in enumerate(target.Shape.Faces, start=1):
            label = f"{label_prefix}{index:03d}"
            center = face.CenterOfMass
            normal = face_normal(face)
            names = add_face_label(doc, label, center, normal, text_height=3.5, marker_radius=0.7)
            generated_names.extend(names)
            for name in names:
                group.addObject(doc.getObject(name))

            bbox = face.BoundBox
            writer.writerow(
                [
                    label,
                    object_name,
                    index,
                    f"{face.Area:.6f}",
                    f"{center.x:.6f}",
                    f"{center.y:.6f}",
                    f"{center.z:.6f}",
                    f"{normal.x:.6f}",
                    f"{normal.y:.6f}",
                    f"{normal.z:.6f}",
                    f"{bbox.XMin:.6f}",
                    f"{bbox.XMax:.6f}",
                    f"{bbox.YMin:.6f}",
                    f"{bbox.YMax:.6f}",
                    f"{bbox.ZMin:.6f}",
                    f"{bbox.ZMax:.6f}",
                ]
            )

    doc.recompute()
    os.makedirs(os.path.dirname(output_model), exist_ok=True)
    doc.saveAs(output_model)
    restore_gui_metadata(output_model, gui_metadata, {obj.Name for obj in doc.Objects})
    print(f"Saved {output_model}")
    print(f"Saved {csv_path}")
    print(f"Labeled {len(target.Shape.Faces)} faces on {object_name}")
    App.closeDocument(doc.Name)


def main(argv: list[str] | None = None) -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--input", default="models/macintosh_ipad_lcd_case.FCStd")
    parser.add_argument("--output", default="models/macintosh_ipad_lcd_case_front_face_labels.FCStd")
    parser.add_argument("--csv", default="exports/front_case_shell_face_labels.csv")
    parser.add_argument("--object", default="front_case_shell")
    parser.add_argument("--prefix", default="F")
    args, _ = parser.parse_known_args(argv)

    annotate_faces(args.input, args.output, args.csv, args.object, args.prefix)


if __name__ == "__main__":
    main(sys.argv[1:])
