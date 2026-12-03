# CadQuery Parametric Parts

Small Python project that generates **parametric 3D-printable parts** with [CadQuery](https://github.com/CadQuery/cadquery) and exports them to **STEP** and **STL**.

I built it to learn CadQuery hands-on. My background is in web development and applied AI, so the goal was to treat CAD like code: parts are plain functions with validated parameters, covered by tests, and generated from a CLI.

> **Level:** basic. This is a personal learning project, not production CAD work.

## What it does

| Part | Function | Parameters |
|---|---|---|
| Desk phone stand (inclined back, front lip, cable slot) | `phone_stand()` | `width`, `depth`, `thickness`, `angle_deg`, `lip_height`, `slot_width` |
| Hollow box with a lid that fits with clearance | `box_with_lid()` | `length`, `width`, `height`, `wall`, `clearance` |

All dimensions are in millimetres. Invalid inputs (negative sizes, impossible angles, walls thicker than the box) raise `ValueError` instead of producing broken geometry.

## Project structure

```
src/
  parts.py     # parametric geometry (returns cadquery.Workplane)
  export.py    # CLI that writes .step and .stl files
tests/
  test_parts.py
requirements.txt
```

## Getting started

```bash
python -m venv .venv
.venv\Scripts\activate        # Windows
# source .venv/bin/activate   # macOS / Linux
pip install -r requirements.txt
```

Generate parts:

```bash
python -m src.export --part all
python -m src.export --part phone_stand --width 90 --angle 70
python -m src.export --part box_with_lid --length 80 --width 50
```

Files are written to `output/` (ignored by git). Open the `.step` files in any CAD viewer, or slice the `.stl` files for 3D printing.

## Tests

```bash
pytest
```

The tests check that every generated solid is valid, that dimensions respond to parameters, that the box is actually hollow, that the lid matches the box footprint, and that bad input is rejected.

## Design notes

- **Parts return `Workplane` objects**, so they can be exported, combined or modified by other code.
- **Validation lives next to the geometry**, which keeps the CLI thin.
- **`box_with_lid` returns two parts** (`box`, `lid`) so each can be printed separately; `clearance` compensates for printer tolerance.

## Possible next steps

- Add mounting holes and chamfers as optional parameters.
- Add more parts (cable organizer, wall bracket).
- Render previews for the README.

## Tech

Python 3.12 · CadQuery · pytest
