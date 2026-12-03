import pytest

from src import parts


def test_phone_stand_is_a_valid_solid():
    stand = parts.phone_stand()
    assert stand.val().isValid()
    assert parts.volume(stand) > 0


def test_phone_stand_width_is_respected():
    x, _, _ = parts.bounding_box(parts.phone_stand(width=100.0))
    assert x == pytest.approx(100.0, abs=0.5)


def test_wider_stand_has_more_volume():
    small = parts.volume(parts.phone_stand(width=60.0))
    large = parts.volume(parts.phone_stand(width=100.0))
    assert large > small


@pytest.mark.parametrize(
    "kwargs",
    [{"angle_deg": 10.0}, {"angle_deg": 90.0}, {"width": -1.0}, {"slot_width": 200.0}],
)
def test_phone_stand_rejects_invalid_input(kwargs):
    with pytest.raises(ValueError):
        parts.phone_stand(**kwargs)


def test_box_and_lid_are_valid_and_lid_fits_inside_footprint():
    box, lid = parts.box_with_lid(length=60.0, width=40.0, wall=2.0)
    assert box.val().isValid()
    assert lid.val().isValid()
    bx, by, _ = parts.bounding_box(box)
    lx, ly, _ = parts.bounding_box(lid)
    assert lx == pytest.approx(bx, abs=0.01)
    assert ly == pytest.approx(by, abs=0.01)


def test_box_is_hollow():
    box, _ = parts.box_with_lid(length=60.0, width=40.0, height=25.0, wall=2.0)
    solid_volume = 60.0 * 40.0 * 25.0
    assert parts.volume(box) < solid_volume


def test_box_rejects_walls_that_are_too_thick():
    with pytest.raises(ValueError):
        parts.box_with_lid(length=10.0, width=10.0, wall=6.0)
