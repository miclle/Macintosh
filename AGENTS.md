# Agent Notes

## Source of truth

- Edit `scripts/generate_macintosh_case.py` for generated model geometry.
- Edit `scripts/model_review_cleanup.py` for shared review cleanup that must
  apply to both the main model and the point-label model.
- Edit `scripts/annotate_point_labels.py` only for point labels, marker text,
  and CSV export behavior.
- Keep `models/macintosh_ipad_lcd_case.FCStd` and
  `models/macintosh_ipad_lcd_case_front_point_labels.FCStd` aligned in their
  base shell geometry. The point-label model should only add review labels.

## Current boundaries

- The current main FCStd is review-cleaned shell geometry and is intentionally
  not watertight. Do not assume `front_case_shell` or `rear_case_shell` are
  closed solids unless a future fabrication task explicitly restores closure.
- The rear shell bottom is an integral closed face. The separate removable
  bottom plate is no longer generated.
- The face-label workflow was removed. Do not reintroduce
  `scripts/annotate_face_labels.py`, `models/macintosh_ipad_lcd_case_front_face_labels.FCStd`,
  or `exports/front_case_shell_face_labels.csv` unless the user explicitly asks.
- Front I/O details, front badge details, LED/button details, and unsupported
  decorative parts have been removed from the current model.
- `scripts/generate_svg_drawings.py` intentionally generates a six-view
  dimension sheet from dimensional layout rules. It is not a FreeCAD TechDraw
  projection. When model parameters or feature positions change in
  `scripts/generate_macintosh_case.py`, keep the SVG generator's mirrored
  constants and formulas in sync.

## Commands

Regenerate the main model:

```sh
freecadcmd scripts/generate_macintosh_case.py
```

Regenerate point labels and point CSV:

```sh
freecadcmd scripts/annotate_point_labels.py
```

Regenerate the SVG drawing sheet:

```sh
python scripts/generate_svg_drawings.py
```

Run tests:

```sh
python -m unittest discover -s tests
```

Clean generated FreeCAD backups and Python caches when needed:

```sh
find models scripts tests -name '__pycache__' -type d -prune -exec rm -rf {} +
find models -name '*.FCBak' -type f -delete
```

## Review workflow

- For screenshot-based face or line cleanup, inspect
  `exports/front_case_shell_point_labels.csv` first, then use FreeCAD geometry
  inspection for face bounding boxes before changing cleanup rules.
- Prefer changing shared cleanup rules when both the main model and point-label
  model must show the same cleaned base geometry.
- Stage only the relevant scripts, tests, generated FCStd/STEP/CSV/SVG files,
  and docs for the requested change. Leave unrelated worktree changes alone.
