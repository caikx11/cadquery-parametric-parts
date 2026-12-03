"""Parametric 3D parts built with CadQuery.

Each function returns a ``cadquery.Workplane`` so the result can be exported
to STEP/STL or combined with other geometry. All dimensions are in millimetres.
"""
from __future__ import annotations

import cadquery as cq


def phone_stand(
    width: float = 80.0,
    depth: float = 70.0,
    thickness: float = 6.0,
    angle_deg: float = 65.0,
    lip_height: float = 12.0,
    slot_width: float = 14.0,
) -> cq.Workplane:
    """Desk phone stand: a flat base, an inclined back and a front lip.

    ``slot_width`` is the opening for the charging cable at the bottom.
    """
    if min(width, depth, thickness, lip_height) <= 0:
        raise ValueError("width, depth, thickness and lip_height must be positive")
    if not 30.0 <= angle_deg <= 85.0:
        raise ValueError("angle_deg must be between 30 and 85")
    if slot_width >= width:
        raise ValueError("slot_width must be smaller than width")

    base = cq.Workplane("XY").box(width, depth, thickness, centered=(True, False, False))

    lip = (
        cq.Workplane("XY")
        .box(width, thickness, lip_height, centered=(True, False, False))
        .translate((0, 0, thickness))
    )

    back_length = depth * 0.9
    back = (
        cq.Workplane("XY")
        .box(width, thickness, back_length, centered=(True, False, False))
        .rotate((0, 0, 0), (1, 0, 0), -(90.0 - angle_deg))
        .translate((0, depth - thickness, thickness))
    )

    stand = base.union(lip).union(back)

    # Cable slot through the lip.
    slot = (
        cq.Workplane("XY")
        .box(slot_width, thickness * 3, lip_height, centered=(True, False, False))
        .translate((0, -thickness, thickness))
    )
    return stand.cut(slot).edges("|Z").fillet(min(2.0, thickness / 3))


def box_with_lid(
    length: float = 60.0,
    width: float = 40.0,
    height: float = 25.0,
    wall: float = 2.0,
    clearance: float = 0.3,
) -> tuple[cq.Workplane, cq.Workplane]:
    """Hollow box plus a lid that fits it with a small clearance.

    Returns ``(box, lid)`` so each part can be exported and printed separately.
    """
    if min(length, width, height, wall) <= 0:
        raise ValueError("length, width, height and wall must be positive")
    if wall * 2 >= min(length, width):
        raise ValueError("wall is too thick for the given length/width")

    box = (
        cq.Workplane("XY")
        .box(length, width, height, centered=(True, True, False))
        .faces(">Z")
        .shell(-wall)
    )

    inner_l = length - 2 * wall - 2 * clearance
    inner_w = width - 2 * wall - 2 * clearance
    plug = cq.Workplane("XY").box(inner_l, inner_w, wall, centered=(True, True, False))
    top = cq.Workplane("XY").box(length, width, wall, centered=(True, True, False))
    lid = top.union(plug.translate((0, 0, wall)))
    return box, lid


def volume(part: cq.Workplane) -> float:
    """Volume of a part in mm^3."""
    return part.val().Volume()


def bounding_box(part: cq.Workplane) -> tuple[float, float, float]:
    """Overall (x, y, z) size of a part in mm."""
    bb = part.val().BoundingBox()
    return (bb.xlen, bb.ylen, bb.zlen)
