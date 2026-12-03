"""Command line entry point: generate parts and export them to STEP and STL.

Usage:
    python -m src.export --part phone_stand --width 90 --angle 70
    python -m src.export --part box_with_lid --length 80 --width 50
    python -m src.export --part all
"""
from __future__ import annotations

import argparse
from pathlib import Path

import cadquery as cq

from src import parts

OUTPUT_DIR = Path(__file__).resolve().parent.parent / "output"


def _save(part: cq.Workplane, name: str) -> list[Path]:
    OUTPUT_DIR.mkdir(exist_ok=True)
    written = []
    for ext in ("step", "stl"):
        path = OUTPUT_DIR / f"{name}.{ext}"
        cq.exporters.export(part, str(path))
        written.append(path)
    return written


def build_parser() -> argparse.ArgumentParser:
    p = argparse.ArgumentParser(description="Generate parametric parts with CadQuery")
    p.add_argument("--part", choices=["phone_stand", "box_with_lid", "all"], default="all")
    p.add_argument("--width", type=float)
    p.add_argument("--length", type=float)
    p.add_argument("--angle", type=float, help="stand inclination in degrees")
    return p


def main(argv: list[str] | None = None) -> int:
    args = build_parser().parse_args(argv)
    files: list[Path] = []

    if args.part in ("phone_stand", "all"):
        kwargs = {}
        if args.width is not None:
            kwargs["width"] = args.width
        if args.angle is not None:
            kwargs["angle_deg"] = args.angle
        files += _save(parts.phone_stand(**kwargs), "phone_stand")

    if args.part in ("box_with_lid", "all"):
        kwargs = {}
        if args.length is not None:
            kwargs["length"] = args.length
        if args.width is not None:
            kwargs["width"] = args.width
        box, lid = parts.box_with_lid(**kwargs)
        files += _save(box, "box")
        files += _save(lid, "lid")

    for f in files:
        print(f"wrote {f}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
