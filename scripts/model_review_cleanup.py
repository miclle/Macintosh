"""Shared cleanup rules for the simplified case review geometry."""

from __future__ import annotations


def redundant_review_faces(object_name: str, shape, params, top_handle_recess_bottom_z, tolerance: float):
    inner_top_z = top_handle_recess_bottom_z() - params.top_handle_recess_floor_thickness
    inner_left_x = -params.body_width / 2.0 + params.wall
    inner_right_x = params.body_width / 2.0 - params.wall
    rear_inner_y = params.body_depth - 16.0
    rear_front_inner_y = 18.0
    rear_inner_floor_z = 14.0
    rear_lower_plate_rim_floor_z = 0.0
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
    rear_front_left_lower_horizontal_min_x = -params.body_width / 2.0
    rear_front_left_lower_horizontal_max_x = inner_left_x
    rear_front_right_lower_horizontal_min_x = inner_right_x
    rear_front_right_lower_horizontal_max_x = params.body_width / 2.0
    rear_upper_front_strip_min_z = inner_top_z
    rear_upper_front_strip_max_z = params.body_height + 1.0
    rear_upper_front_sloped_wall_min_y = 1.0
    rear_upper_front_sloped_wall_max_y = 27.0
    rear_upper_front_sloped_wall_min_z = 58.0
    rear_upper_front_sloped_wall_max_z = 262.0
    rear_upper_front_sloped_panel_min_y = 38.0
    rear_upper_front_sloped_panel_max_y = 43.0
    rear_upper_front_sloped_panel_min_z = 221.0
    rear_upper_front_sloped_panel_max_z = 256.0
    rear_upper_front_cap_panel_min_y = 25.0
    rear_upper_front_cap_panel_max_y = 43.0
    rear_upper_front_cap_panel_min_z = 255.0
    rear_upper_front_cap_panel_max_z = 258.0
    front_inner_left_x = -params.body_width / 2.0 + params.wall
    front_inner_right_x = params.body_width / 2.0 - params.wall
    front_lower_inner_floor_z = 14.0
    front_lower_inner_floor_front_y = 18.0
    front_lower_inner_floor_back_y = -6.0
    front_lower_inner_back_wall_y = -6.0
    front_lower_inner_left_wall_x = front_inner_left_x
    front_lower_inner_right_wall_x = front_inner_right_x
    front_lower_left_horizontal_min_x = -params.body_width / 2.0
    front_lower_left_horizontal_max_x = front_inner_left_x
    front_lower_right_horizontal_min_x = front_inner_right_x
    front_lower_right_horizontal_max_x = params.body_width / 2.0
    front_upper_sloped_wall_min_y = 1.0
    front_upper_sloped_wall_max_y = 27.0
    front_upper_sloped_wall_min_z = 58.0
    front_upper_sloped_wall_max_z = 262.0
    front_upper_inner_hanging_strip_min_y = 0.0
    front_upper_inner_hanging_strip_max_y = 27.0
    front_upper_inner_hanging_strip_min_z = 257.0
    front_upper_inner_hanging_strip_max_z = 261.0
    front_lower_slope_hanging_strip_min_y = -26.0
    front_lower_slope_hanging_strip_max_y = -6.0
    front_lower_slope_hanging_strip_min_z = 42.0
    front_lower_slope_hanging_strip_max_z = 46.0
    front_lcd_rear_lower_internal_strip_min_y = -22.4
    front_lcd_rear_lower_internal_strip_max_y = -18.0
    front_lcd_rear_lower_internal_strip_min_z = 88.0
    front_lcd_rear_lower_internal_strip_max_z = 93.0
    front_lower_inner_upper_wall_min_z = 39.0
    front_lower_inner_upper_wall_max_z = 58.0
    front_lower_inner_back_y = -7.0
    front_lower_side_remnant_min_z = 39.0
    front_lower_side_remnant_max_y = 17.5
    front_lower_front_y = 18.0
    faces = []
    for face in shape.Faces:
        bbox = face.BoundBox
        if object_name == "rear_case_shell" and (
            face.Area > (inner_right_x - inner_left_x) * 100.0
            and abs(bbox.ZMin - inner_top_z) <= tolerance
            and abs(bbox.ZMax - inner_top_z) <= tolerance
            and bbox.XMin <= inner_left_x + tolerance
            and bbox.XMax >= inner_right_x - tolerance
            and bbox.YMin > params.wall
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
            and bbox.YMin <= params.wall
            and bbox.YMax >= rear_inner_y - tolerance
            and bbox.ZMin <= 14.0 + tolerance
            and bbox.ZMax >= inner_top_z - tolerance
        ):
            faces.append(face)
        elif object_name == "rear_case_shell" and (
            face.Area > 30000.0
            and abs(bbox.XMin - inner_left_x) <= tolerance
            and abs(bbox.XMax - inner_left_x) <= tolerance
            and bbox.YMin <= params.wall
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
            and bbox.XMin <= -params.body_width / 2.0 + tolerance
            and bbox.XMax >= params.body_width / 2.0 - tolerance
            and bbox.YMin <= params.wall / 2.0
            and bbox.YMax >= rear_front_inner_y - tolerance
            and abs(bbox.ZMin - rear_front_lower_horizontal_z) <= tolerance
            and abs(bbox.ZMax - rear_front_lower_horizontal_z) <= tolerance
        ):
            faces.append(face)
        elif object_name == "rear_case_shell" and (
            face.Area > 50.0
            and abs(bbox.XMin - rear_front_left_lower_horizontal_min_x) <= tolerance
            and abs(bbox.XMax - rear_front_left_lower_horizontal_max_x) <= tolerance
            and bbox.YMin <= params.wall / 2.0
            and bbox.YMax >= rear_front_inner_y - tolerance
            and abs(bbox.ZMin - rear_front_lower_horizontal_z) <= tolerance
            and abs(bbox.ZMax - rear_front_lower_horizontal_z) <= tolerance
        ):
            faces.append(face)
        elif object_name == "rear_case_shell" and (
            face.Area > 50.0
            and abs(bbox.XMin - rear_front_right_lower_horizontal_min_x) <= tolerance
            and abs(bbox.XMax - rear_front_right_lower_horizontal_max_x) <= tolerance
            and bbox.YMin <= params.wall / 2.0
            and bbox.YMax >= rear_front_inner_y - tolerance
            and abs(bbox.ZMin - rear_front_lower_horizontal_z) <= tolerance
            and abs(bbox.ZMax - rear_front_lower_horizontal_z) <= tolerance
        ):
            faces.append(face)
        elif object_name == "rear_case_shell" and (
            face.Area > 3000.0
            and bbox.XMin <= -params.body_width / 2.0 + tolerance
            and bbox.XMax >= params.body_width / 2.0 - tolerance
            and abs(bbox.YMin - rear_front_inner_y) <= tolerance
            and abs(bbox.YMax - rear_front_inner_y) <= tolerance
            and abs(bbox.ZMin - rear_lower_plate_rim_floor_z) <= tolerance
            and abs(bbox.ZMax - rear_front_bottom_baffle_max_z) <= tolerance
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
                    and bbox.YMax >= rear_plate_baffle_back_y - params.wall / 3.0 - tolerance
                )
                or (
                    abs(bbox.XMin - rear_plate_baffle_right_x) <= tolerance
                    and abs(bbox.XMax - rear_plate_baffle_right_x) <= tolerance
                    and bbox.YMin <= rear_plate_baffle_side_front_y + tolerance
                    and bbox.YMax >= rear_plate_baffle_back_y - params.wall / 3.0 - tolerance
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
        elif object_name == "rear_case_shell" and (
            face.Area > 2000.0
            and bbox.XMin <= -params.body_width / 2.0 + tolerance
            and bbox.XMax >= params.body_width / 2.0 - tolerance
            and bbox.YMin >= rear_upper_front_sloped_wall_min_y - tolerance
            and bbox.YMax <= rear_upper_front_sloped_wall_max_y + tolerance
            and bbox.ZMin >= rear_upper_front_sloped_wall_min_z - tolerance
            and bbox.ZMax <= rear_upper_front_sloped_wall_max_z + tolerance
        ):
            faces.append(face)
        elif object_name == "rear_case_shell" and (
            face.Area > 7000.0
            and bbox.XMin <= inner_left_x + tolerance
            and bbox.XMax >= inner_right_x - tolerance
            and bbox.YMin >= rear_upper_front_sloped_panel_min_y - tolerance
            and bbox.YMax <= rear_upper_front_sloped_panel_max_y + tolerance
            and bbox.ZMin >= rear_upper_front_sloped_panel_min_z - tolerance
            and bbox.ZMax <= rear_upper_front_sloped_panel_max_z + tolerance
        ):
            faces.append(face)
        elif object_name == "rear_case_shell" and (
            face.Area > 3000.0
            and bbox.XMin <= inner_left_x + tolerance
            and bbox.XMax >= inner_right_x - tolerance
            and bbox.YMin >= rear_upper_front_cap_panel_min_y - tolerance
            and bbox.YMax <= rear_upper_front_cap_panel_max_y + tolerance
            and bbox.ZMin >= rear_upper_front_cap_panel_min_z - tolerance
            and bbox.ZMax <= rear_upper_front_cap_panel_max_z + tolerance
        ):
            faces.append(face)
        elif object_name == "front_case_shell" and (
            face.Area > 1000.0
            and bbox.XMin <= front_inner_left_x + tolerance
            and bbox.XMax >= front_inner_right_x - tolerance
            and abs(bbox.YMin - front_lower_inner_floor_back_y) <= tolerance
            and abs(bbox.YMax - front_lower_inner_floor_front_y) <= tolerance
            and abs(bbox.ZMin - front_lower_inner_floor_z) <= tolerance
            and abs(bbox.ZMax - front_lower_inner_floor_z) <= tolerance
        ):
            faces.append(face)
        elif object_name == "front_case_shell" and (
            face.Area > 1000.0
            and bbox.XMin <= front_inner_left_x + tolerance
            and bbox.XMax >= front_inner_right_x - tolerance
            and abs(bbox.YMin - front_lower_inner_back_wall_y) <= tolerance
            and abs(bbox.YMax - front_lower_inner_back_wall_y) <= tolerance
            and bbox.ZMin <= front_lower_inner_floor_z + tolerance
            and bbox.ZMax >= 40.0 - tolerance
        ):
            faces.append(face)
        elif object_name == "front_case_shell" and (
            face.Area > 500.0
            and abs(bbox.XMin - front_lower_inner_right_wall_x) <= tolerance
            and abs(bbox.XMax - front_lower_inner_right_wall_x) <= tolerance
            and abs(bbox.YMin - front_lower_inner_floor_back_y) <= tolerance
            and abs(bbox.YMax - front_lower_inner_floor_front_y) <= tolerance
            and bbox.ZMin <= front_lower_inner_floor_z + tolerance
            and bbox.ZMax >= 55.0 - tolerance
        ):
            faces.append(face)
        elif object_name == "front_case_shell" and (
            face.Area > 500.0
            and abs(bbox.XMin - front_lower_inner_left_wall_x) <= tolerance
            and abs(bbox.XMax - front_lower_inner_left_wall_x) <= tolerance
            and abs(bbox.YMin - front_lower_inner_floor_back_y) <= tolerance
            and abs(bbox.YMax - front_lower_inner_floor_front_y) <= tolerance
            and bbox.ZMin <= front_lower_inner_floor_z + tolerance
            and bbox.ZMax >= 55.0 - tolerance
        ):
            faces.append(face)
        elif object_name == "front_case_shell" and (
            face.Area > 50.0
            and abs(bbox.XMin - front_lower_right_horizontal_min_x) <= tolerance
            and abs(bbox.XMax - front_lower_right_horizontal_max_x) <= tolerance
            and bbox.YMin <= params.wall / 2.0
            and bbox.YMax >= front_lower_front_y - tolerance
            and abs(bbox.ZMin - rear_front_lower_horizontal_z) <= tolerance
            and abs(bbox.ZMax - rear_front_lower_horizontal_z) <= tolerance
        ):
            faces.append(face)
        elif object_name == "front_case_shell" and (
            face.Area > 50.0
            and abs(bbox.XMin - front_lower_left_horizontal_min_x) <= tolerance
            and abs(bbox.XMax - front_lower_left_horizontal_max_x) <= tolerance
            and bbox.YMin <= params.wall / 2.0
            and bbox.YMax >= front_lower_front_y - tolerance
            and abs(bbox.ZMin - rear_front_lower_horizontal_z) <= tolerance
            and abs(bbox.ZMax - rear_front_lower_horizontal_z) <= tolerance
        ):
            faces.append(face)
        elif object_name == "front_case_shell" and (
            face.Area > 2000.0
            and bbox.XMin <= -params.body_width / 2.0 + tolerance
            and bbox.XMax >= params.body_width / 2.0 - tolerance
            and bbox.YMin >= front_upper_sloped_wall_min_y - tolerance
            and bbox.YMax <= front_upper_sloped_wall_max_y + tolerance
            and bbox.ZMin >= front_upper_sloped_wall_min_z - tolerance
            and bbox.ZMax <= front_upper_sloped_wall_max_z + tolerance
        ):
            faces.append(face)
        elif object_name == "front_case_shell" and (
            face.Area > 5000.0
            and bbox.XMin <= front_inner_left_x + tolerance
            and bbox.XMax >= front_inner_right_x - tolerance
            and bbox.YMin >= front_upper_inner_hanging_strip_min_y - tolerance
            and bbox.YMax <= front_upper_inner_hanging_strip_max_y + tolerance
            and bbox.ZMin >= front_upper_inner_hanging_strip_min_z - tolerance
            and bbox.ZMax <= front_upper_inner_hanging_strip_max_z + tolerance
        ):
            faces.append(face)
        elif object_name == "front_case_shell" and (
            face.Area > 4000.0
            and bbox.XMin <= front_inner_left_x + tolerance
            and bbox.XMax >= front_inner_right_x - tolerance
            and bbox.YMin >= front_lower_slope_hanging_strip_min_y - tolerance
            and bbox.YMax <= front_lower_slope_hanging_strip_max_y + tolerance
            and bbox.ZMin >= front_lower_slope_hanging_strip_min_z - tolerance
            and bbox.ZMax <= front_lower_slope_hanging_strip_max_z + tolerance
        ):
            faces.append(face)
        elif object_name == "front_case_shell" and (
            face.Area > 50.0
            and bbox.XMin <= -105.0 + tolerance
            and bbox.XMax >= 105.0 - tolerance
            and bbox.YMin >= front_lcd_rear_lower_internal_strip_min_y - tolerance
            and bbox.YMax <= front_lcd_rear_lower_internal_strip_max_y + tolerance
            and bbox.ZMin >= front_lcd_rear_lower_internal_strip_min_z - tolerance
            and bbox.ZMax <= front_lcd_rear_lower_internal_strip_max_z + tolerance
        ):
            faces.append(face)
        elif object_name == "front_case_shell" and (
            face.Area > 300.0
            and abs(bbox.YMin - front_lower_inner_floor_back_y) <= tolerance
            and abs(bbox.YMax - front_lower_inner_floor_front_y) <= tolerance
            and bbox.ZMin >= front_lower_inner_upper_wall_min_z - tolerance
            and bbox.ZMax <= front_lower_inner_upper_wall_max_z + tolerance
            and (
                (
                    abs(bbox.XMin - front_lower_inner_left_wall_x) <= tolerance
                    and abs(bbox.XMax - front_lower_inner_left_wall_x) <= tolerance
                )
                or (
                    abs(bbox.XMin - front_lower_inner_right_wall_x) <= tolerance
                    and abs(bbox.XMax - front_lower_inner_right_wall_x) <= tolerance
                )
            )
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
            face.Area > 3000.0
            and bbox.XMin <= -params.body_width / 2.0 + tolerance
            and bbox.XMax >= params.body_width / 2.0 - tolerance
            and abs(bbox.YMin - front_lower_front_y) <= tolerance
            and abs(bbox.YMax - front_lower_front_y) <= tolerance
            and abs(bbox.ZMin) <= tolerance
            and bbox.ZMax >= 58.0 - tolerance
        ):
            faces.append(face)
        elif object_name == "front_case_shell" and (
            40.0 <= face.Area <= 50.0
            and abs(bbox.YMin - front_lower_front_y) <= tolerance
            and bbox.YMax <= 22.0 + tolerance
            and bbox.ZMin >= 190.0 - tolerance
            and abs(bbox.ZMax - 221.0) <= tolerance
            and (
                (
                    abs(bbox.XMin - front_inner_left_x) <= tolerance
                    and abs(bbox.XMax - front_inner_left_x) <= tolerance
                )
                or (
                    abs(bbox.XMin - front_inner_right_x) <= tolerance
                    and abs(bbox.XMax - front_inner_right_x) <= tolerance
                )
            )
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


def review_shape_without_redundant_faces(object_name: str, shape, params, top_handle_recess_bottom_z, tolerance: float):
    faces = redundant_review_faces(object_name, shape, params, top_handle_recess_bottom_z, tolerance)
    if not faces:
        return shape
    try:
        return shape.removeShape(faces)
    except Exception:
        return shape
