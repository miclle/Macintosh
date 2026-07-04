"""Generate dimensioned SVG orthographic drawings for the Macintosh case."""

from __future__ import annotations

from dataclasses import dataclass
from pathlib import Path
import html
import math


@dataclass(frozen=True)
class Params:
    lcd_width: float = 210.0
    lcd_height: float = 160.0
    body_width: float = 230.0
    body_depth: float = 228.0
    body_height: float = 275.0
    wall: float = 4.0
    front_tilt_deg: float = -7.0
    screen_z: float = 92.0
    screen_flat_frame_width: float = 5.0
    screen_bezel_slope_width: float = 3.0
    screen_bezel_slope_angle_deg: float = 30.0
    screen_lower_forward_y: float = -28.0
    top_handle_recess_base_depth: float = 34.0
    top_handle_recess_depth_scale: float = 1.5
    top_handle_recess_length: float = 128.0
    rear_side_vent_panel_front_y: float = 18.0
    rear_side_vent_horizontal_margin: float = 38.0
    rear_side_vent_bottom_margin: float = 42.0
    rear_side_vent_row_spacing: float = 8.0
    rear_side_vent_slot_width: float = 3.0
    rear_side_vent_slot_height: float = 2.4
    io_z: float = 50.0


P = Params()


def screen_frame_margin() -> float:
    return P.screen_flat_frame_width + P.screen_bezel_slope_width


def screen_bezel_recess_depth() -> float:
    return P.screen_bezel_slope_width * math.tan(math.radians(P.screen_bezel_slope_angle_deg))


def top_handle_recess_width() -> float:
    return P.body_width * 3.0 / 7.0


def top_handle_recess_depth() -> float:
    return P.top_handle_recess_base_depth * P.top_handle_recess_depth_scale


def top_handle_recess_bottom_z() -> float:
    return P.body_height - top_handle_recess_depth()


def rear_side_vent_y_origin() -> float:
    return P.rear_side_vent_panel_front_y + P.rear_side_vent_horizontal_margin


def rear_side_vent_length() -> float:
    return P.body_depth - P.rear_side_vent_panel_front_y - 2 * P.rear_side_vent_horizontal_margin


def front_y_at(z: float) -> float:
    front_tilt_slope = math.tan(math.radians(abs(P.front_tilt_deg)))
    return P.screen_lower_forward_y + (z - 58.0) * front_tilt_slope


def visible_height() -> float:
    return P.screen_z + P.lcd_height + screen_frame_margin() + 2


def front_depth_min() -> float:
    return min(-10.0, front_y_at(P.io_z - 8))


class Svg:
    def __init__(self, width: float, height: float) -> None:
        self.width = width
        self.height = height
        self.parts: list[str] = []

    def add(self, text: str) -> None:
        self.parts.append(text)

    def line(self, x1: float, y1: float, x2: float, y2: float, cls: str = "edge", marker: bool = False) -> None:
        marker_attr = ' marker-start="url(#arrow)" marker-end="url(#arrow)"' if marker else ""
        self.add(f'<line class="{cls}" x1="{x1:.2f}" y1="{y1:.2f}" x2="{x2:.2f}" y2="{y2:.2f}"{marker_attr}/>')

    def rect(self, x: float, y: float, width: float, height: float, cls: str = "edge") -> None:
        self.add(f'<rect class="{cls}" x="{x:.2f}" y="{y:.2f}" width="{width:.2f}" height="{height:.2f}"/>')

    def polyline(self, points: list[tuple[float, float]], cls: str = "edge") -> None:
        encoded = " ".join(f"{x:.2f},{y:.2f}" for x, y in points)
        self.add(f'<polyline class="{cls}" points="{encoded}"/>')

    def text(self, x: float, y: float, value: str, cls: str = "label", anchor: str = "middle") -> None:
        self.add(f'<text class="{cls}" x="{x:.2f}" y="{y:.2f}" text-anchor="{anchor}">{html.escape(value)}</text>')

    def title(self, x: float, y: float, value: str) -> None:
        self.text(x, y, value, "title")

    def dimension_h(self, x1: float, x2: float, y: float, ref_y: float, label: str) -> None:
        self.line(x1, ref_y, x1, y, "dim-ext")
        self.line(x2, ref_y, x2, y, "dim-ext")
        self.line(x1, y, x2, y, "dim", marker=True)
        self.text((x1 + x2) / 2, y - 3, label, "dim-label")

    def dimension_v(self, y1: float, y2: float, x: float, ref_x: float, label: str) -> None:
        self.line(ref_x, y1, x, y1, "dim-ext")
        self.line(ref_x, y2, x, y2, "dim-ext")
        self.line(x, y1, x, y2, "dim", marker=True)
        self.add(
            f'<text class="dim-label" x="{x - 3:.2f}" y="{((y1 + y2) / 2):.2f}" '
            f'text-anchor="middle" transform="rotate(-90 {x - 3:.2f} {((y1 + y2) / 2):.2f})">{html.escape(label)}</text>'
        )

    def note(self, x: float, y: float, lines: list[str]) -> None:
        self.rect(x - 4, y - 9, 105, 7 + 6 * len(lines), "note-box")
        for index, line in enumerate(lines):
            self.text(x, y + 6 * index, line, "note", "start")

    def render(self) -> str:
        body = "\n  ".join(self.parts)
        return f'''<svg xmlns="http://www.w3.org/2000/svg" width="{self.width:.0f}mm" height="{self.height:.0f}mm" viewBox="0 0 {self.width:.0f} {self.height:.0f}">
  <defs>
    <marker id="arrow" markerWidth="5" markerHeight="5" refX="2.5" refY="2.5" orient="auto-start-reverse">
      <path d="M0,0 L5,2.5 L0,5 z" class="arrow"/>
    </marker>
  </defs>
  <style>
    .sheet {{ fill: #fff; }}
    .edge {{ fill: none; stroke: #111; stroke-width: 0.45; vector-effect: non-scaling-stroke; }}
    .feature {{ fill: none; stroke: #555; stroke-width: 0.28; vector-effect: non-scaling-stroke; }}
    .hidden {{ fill: none; stroke: #8a8a8a; stroke-width: 0.22; stroke-dasharray: 2 1.4; vector-effect: non-scaling-stroke; }}
    .glass {{ fill: #dce6f8; stroke: #333; stroke-width: 0.3; vector-effect: non-scaling-stroke; }}
    .dim {{ fill: none; stroke: #0b5cad; stroke-width: 0.24; vector-effect: non-scaling-stroke; }}
    .dim-ext {{ fill: none; stroke: #0b5cad; stroke-width: 0.18; vector-effect: non-scaling-stroke; }}
    .arrow {{ fill: #0b5cad; }}
    .title {{ font: 700 5px Arial, sans-serif; fill: #111; }}
    .label {{ font: 3.8px Arial, sans-serif; fill: #111; }}
    .dim-label {{ font: 3.4px Arial, sans-serif; fill: #0b5cad; paint-order: stroke; stroke: #fff; stroke-width: 1.2; }}
    .note {{ font: 3.2px Arial, sans-serif; fill: #333; }}
    .note-box {{ fill: #fff; stroke: #bbb; stroke-width: 0.2; }}
  </style>
  <rect class="sheet" x="0" y="0" width="{self.width:.0f}" height="{self.height:.0f}"/>
  {body}
</svg>
'''


def add_xz_view(svg: Svg, ox: float, oy: float, title: str, rear: bool = False) -> None:
    width = P.body_width
    height = visible_height()
    x0 = ox
    y0 = oy

    def sx(x: float) -> float:
        return x0 + x + width / 2

    def sz(z: float) -> float:
        return y0 + height - z

    svg.title(x0 + width / 2, y0 - 18, title)
    svg.rect(x0, y0, width, height, "edge")
    svg.rect(sx(-P.lcd_width / 2), sz(P.screen_z + P.lcd_height), P.lcd_width, P.lcd_height, "glass")
    svg.rect(
        sx(-(P.lcd_width / 2 + screen_frame_margin())),
        sz(P.screen_z + P.lcd_height + screen_frame_margin()),
        P.lcd_width + 2 * screen_frame_margin(),
        P.lcd_height + 2 * screen_frame_margin(),
        "feature",
    )
    for x in (-P.lcd_width / 2 - 4, P.lcd_width / 2 + 4):
        for z in (P.screen_z - 4, P.screen_z + P.lcd_height + 4):
            svg.add(f'<circle class="feature" cx="{sx(x):.2f}" cy="{sz(z):.2f}" r="2.0"/>')

    if rear:
        bay_z = 19
        svg.rect(sx(-P.body_width / 2 + 18), sz(bay_z + 28), P.body_width - 36, 28, "feature")
        svg.rect(sx(P.body_width / 2 - 42), sz(72 + 94), 22, 94, "feature")
        svg.text(x0 + width / 2, sz(15), "rear bottom closed face", "label")
    else:
        panel_z = 14
        svg.rect(sx(-80), sz(panel_z + 42), 160, 42, "feature")
        svg.text(x0 + width / 2, sz(panel_z + 21), "front lower closed panel", "label")

    svg.dimension_h(x0, x0 + width, y0 + height + 18, y0 + height, "230 mm overall width")
    svg.dimension_v(y0, y0 + height, x0 - 20, x0, "262 mm visible height")
    svg.dimension_h(sx(-P.lcd_width / 2), sx(P.lcd_width / 2), sz(P.screen_z + P.lcd_height) - 13, sz(P.screen_z + P.lcd_height), "LCD 210 mm")
    svg.dimension_v(sz(P.screen_z + P.lcd_height), sz(P.screen_z), x0 + width + 20, x0 + width, "LCD 160 mm")
    svg.dimension_v(sz(P.screen_z), y0 + height, x0 + width + 34, x0 + width, "screen bottom 92 mm")
    svg.note(x0, y0 + height + 32, ["All dimensions in mm", "Dimension lines stay outside the part outline"])


def add_yz_side_view(svg: Svg, ox: float, oy: float, title: str, mirrored: bool = False) -> None:
    min_y = front_depth_min()
    max_y = P.body_depth
    depth = max_y - min_y
    height = visible_height()

    def sy(y: float) -> float:
        return ox + y - min_y

    def sz(z: float) -> float:
        return oy + height - z

    front_top_z = visible_height()
    front_bottom_z = P.io_z - 8
    rear_back_y = P.body_depth - 3
    profile = [
        (-10, 0),
        (rear_back_y, 0),
        (rear_back_y, top_handle_recess_bottom_z()),
        (P.body_depth - 25, P.body_height - 20),
        (front_y_at(front_top_z), front_top_z),
        (front_y_at(front_bottom_z), front_bottom_z),
        (-10, front_bottom_z),
        (-10, 0),
    ]
    if mirrored:
        profile = [(max_y - (y - min_y), z) for y, z in profile]

        def side_y(y: float) -> float:
            return ox + max_y - (y - min_y) - min_y
    else:

        def side_y(y: float) -> float:
            return sy(y)

    svg.title(ox + depth / 2, oy - 14, title)
    svg.polyline([(side_y(y), sz(z)) for y, z in profile], "edge")

    vent_y = rear_side_vent_y_origin()
    vent_len = rear_side_vent_length()
    for row in range(6):
        z = P.rear_side_vent_bottom_margin + row * P.rear_side_vent_row_spacing
        x = side_y(vent_y)
        if mirrored:
            x = side_y(vent_y + vent_len)
        svg.rect(x, sz(z + P.rear_side_vent_slot_height), vent_len, P.rear_side_vent_slot_height, "feature")

    svg.rect(side_y(P.body_depth * 0.47), sz(P.body_height), P.top_handle_recess_length, top_handle_recess_depth(), "hidden")
    svg.dimension_h(ox, ox + depth, oy + height + 18, oy + height, "255 mm actual side depth")
    svg.dimension_v(oy, oy + height, ox - 18, ox, "262 mm visible height")
    svg.dimension_h(side_y(vent_y), side_y(vent_y + vent_len), sz(P.rear_side_vent_bottom_margin) + 17, sz(P.rear_side_vent_bottom_margin), "vent run 134 mm")
    svg.dimension_v(sz(P.rear_side_vent_bottom_margin + 5 * P.rear_side_vent_row_spacing + P.rear_side_vent_slot_height), sz(P.rear_side_vent_bottom_margin), ox + depth + 18, ox + depth, "6 vents, 8 mm pitch")
    svg.dimension_v(sz(front_top_z), sz(front_bottom_z), ox + depth + 32, ox + depth, "front slope span")
    svg.note(ox, oy + height + 32, [f"front tilt {abs(P.front_tilt_deg):.1f} deg", f"wall {P.wall:.1f} mm"])


def add_xy_view(svg: Svg, ox: float, oy: float, title: str, bottom: bool = False) -> None:
    min_y = front_depth_min()
    max_y = P.body_depth
    width = P.body_width
    depth = max_y - min_y

    def sx(x: float) -> float:
        return ox + x + width / 2

    def sy(y: float) -> float:
        return oy + max_y - y

    svg.title(ox + width / 2, oy - 14, title)
    svg.rect(ox, oy, width, depth, "edge")
    svg.rect(sx(-width / 2 + P.wall), sy(P.body_depth - P.wall), width - 2 * P.wall, P.body_depth - 2 * P.wall, "hidden")
    if bottom:
        svg.text(ox + width / 2, oy + depth / 2, "integral closed bottom face", "label")
    else:
        handle_w = top_handle_recess_width()
        handle_y = P.body_depth * 0.47
        svg.rect(sx(-handle_w / 2), sy(handle_y + P.top_handle_recess_length), handle_w, P.top_handle_recess_length, "feature")
        svg.text(sx(0), sy(handle_y + P.top_handle_recess_length / 2), "recessed handle", "label")

    svg.dimension_h(ox, ox + width, oy + depth + 18, oy + depth, "230 mm overall width")
    svg.dimension_v(oy, oy + depth, ox - 18, ox, "255 mm actual depth")
    if not bottom:
        handle_w = top_handle_recess_width()
        svg.dimension_h(sx(-handle_w / 2), sx(handle_w / 2), sy(P.body_depth * 0.47 + P.top_handle_recess_length) - 12, sy(P.body_depth * 0.47 + P.top_handle_recess_length), "handle 98.6 mm")
        svg.dimension_v(sy(P.body_depth * 0.47 + P.top_handle_recess_length), sy(P.body_depth * 0.47), ox + width + 18, ox + width, "handle 128 mm")
    svg.note(ox, oy + depth + 32, ["Actual depth includes front lip projection", "Design body depth parameter is 228 mm"])


def build_svg() -> str:
    svg = Svg(1000, 760)
    svg.title(500, 18, "Macintosh iPad LCD Case - Dimensioned Orthographic Drawings")
    svg.text(500, 27, "All faces shown: front, rear, left, right, top, bottom. Units: millimeters.", "label")

    add_xz_view(svg, 55, 55, "Front face")
    add_xz_view(svg, 370, 55, "Rear face", rear=True)
    add_yz_side_view(svg, 55, 385, "Left side")
    add_yz_side_view(svg, 370, 385, "Right side", mirrored=True)
    add_xy_view(svg, 720, 55, "Top face")
    add_xy_view(svg, 720, 385, "Bottom face", bottom=True)
    return svg.render()


def main() -> None:
    repo = Path(__file__).resolve().parents[1]
    output = repo / "exports" / "macintosh_ipad_lcd_case_drawings.svg"
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(build_svg(), encoding="utf-8", newline="\n")
    print(f"Saved {output}")


if __name__ == "__main__":
    main()
