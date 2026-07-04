# Macintosh iPad LCD Case

FreeCAD model for a compact retro iPad LCD enclosure. The current version
follows the latest reference photos: a slanted front face, lower front lip that
projects forward, clean deep side body, slightly lowered rear top with clipped
rear corners, deep recessed top carry handle, inset LCD opening, side vents,
and separate front/rear shell parts with an integral closed rear bottom. It
intentionally does not include a separate keyboard, mouse, stand, dock,
removable bottom plate, front I/O details, front badge details, or face-label
review model.

## Generated files

- `models/macintosh_ipad_lcd_case.FCStd` - native FreeCAD model with the same
  cleaned review geometry as the point-label model, minus labels.
- `models/macintosh_ipad_lcd_case_front_point_labels.FCStd` - point-label
  review copy with numbered vertex markers for visual cleanup work.
- `exports/macintosh_ipad_lcd_case.step` - STEP export for other CAD/CAM tools.
- `exports/macintosh_ipad_lcd_case_drawings.svg` - six-view flat drawing with
  dimension annotations for front, rear, left, right, top, and bottom faces.
- `exports/front_case_shell_point_labels.csv` - exported point coordinates for
  the front-shell review labels.
- `scripts/generate_macintosh_case.py` - parameterized model generator.
- `scripts/generate_svg_drawings.py` - SVG drawing generator.
- `scripts/annotate_point_labels.py` - point-label model and CSV generator.
- `scripts/model_review_cleanup.py` - shared review-geometry cleanup rules used
  by the main model and point-label model.

## Current dimensions

The mechanical constraint is the salvaged iPad LCD:

- LCD opening: 210 x 160 mm

The design envelope is:

- Body: 230 x 228 x 275 mm
- Front face tilt: 7 degrees
- Shell wall: 4 mm
- Soft edge radius: 0.45 mm

The current generated review model has an actual visible envelope of roughly
230 x 254.7 x 261.9 mm because the slanted lower front lip projects forward and
the separate bottom plate has been removed. The rear bottom is now an integral
closed face at z = 0.

## Included model features

- Front and rear main shell parts with the rear shell bottom closed as an
  integral face.
- Side split line with a lower vertical section parallel to the recessed front
  step, a short horizontal jog, and an upper section parallel to the front
  slope.
- Slanted front face with a lower screen/control area that projects forward
  like the reference photos.
- The top surface is one continuous main plane from the front edge to the rear
  clipped section instead of a segmented top-front bevel.
- The lower front transition is a rear-set step instead of ending the slope at
  the LCD frame.
- The LCD installs from inside the enclosure against the front shell, using
  four integral screw bosses around the LCD opening.
- Deep side body with one continuous main top plane and clipped rear top
  corners.
- Clean top surface with a narrower 98.6 x 128 x 51 mm recessed carry-handle
  pocket, finger clearance, and a sealed shell floor below the recess.
- Inset 210 x 160 mm LCD opening with a flush 5 mm front-shell border followed
  by a 3 mm wide, 30 degree inward-sloping bevel toward the LCD center before
  the LCD visual plane; the lower bevel is backed by an integral seal so it is
  closed when viewed from below.
- The lower face of the front upper shell remains sealed below the internal
  relief pocket, leaving a 3 mm floor instead of an open slot.
- Internal LCD retaining bosses: 4.2 mm boss radius, 1.35 mm screw pilot hole
  radius, 9 mm boss depth, positioned just outside the LCD opening.
- Front I/O openings, badge details, LED/button details, unsupported rear
  decorative parts, and the old removable bottom plate are omitted.

## Current modeling boundary

The current `front_case_shell` and `rear_case_shell` objects are review-cleaned
shell geometry, not watertight print-ready solids. They intentionally match the
base geometry in `macintosh_ipad_lcd_case_front_point_labels.FCStd` except that
the point-label model adds marker spheres and text labels. Use these files for
layout and cleanup review. Restore or add solid closure only when the fabrication
workflow needs watertight slicer-ready parts.

## Drawing boundary

`exports/macintosh_ipad_lcd_case_drawings.svg` is a generated six-view
orthographic drawing sheet for visual review and measurement discussion. It
shows the front, rear, left, right, top, and bottom faces with dimension lines
placed outside the part outlines. The SVG is generated from the same dimensional
layout rules used by the model, but it is not a FreeCAD TechDraw projection and
should not replace checking the FCStd/STEP geometry before fabrication.

## Regenerate

Run the generators inside FreeCAD's Python environment:

```sh
freecadcmd scripts/generate_macintosh_case.py
freecadcmd scripts/annotate_point_labels.py
python scripts/generate_svg_drawings.py
```

Measure the real LCD metal frame and any optional modules before fabrication.
Adjust the `Params` values in `scripts/generate_macintosh_case.py`, regenerate,
then export/slice the front and rear shell parts for your printer and material.

Run the unit tests after geometry changes:

```sh
python -m unittest discover -s tests
```
