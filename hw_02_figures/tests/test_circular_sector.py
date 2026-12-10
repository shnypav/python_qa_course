from math import pi

import pytest

from ..src.Circle import Circle
from ..src.CircularSector import CircularSector

pytestmark = pytest.mark.usefixtures("log_test_case")


@pytest.mark.parametrize(
    "radius, angle_degrees, expected_area, expected_perimeter",
    [
        (2, 90, pi, 4 + pi),
        (2, 270, 3 * pi, 4 + 3 * pi),
        (2, 22.5, pi / 4, 4 + pi / 4),
        (0, 90, 0, 0),
    ],
)
def test_sector_calculates_area_and_perimeter(radius, angle_degrees, expected_area, expected_perimeter):
    sector = CircularSector(radius, angle_degrees)
    assert sector.area == pytest.approx(expected_area)
    assert sector.perimeter == pytest.approx(expected_perimeter)


def test_full_turn_matches_circle_area_and_perimeter():
    sector = CircularSector(3, 360)
    circle = Circle(3)
    assert sector.area == pytest.approx(circle.area)
    assert sector.perimeter == pytest.approx(circle.perimeter)


@pytest.mark.parametrize("radius", [-1, float("nan"), float("inf")])
def test_sector_rejects_invalid_radius(radius):
    with pytest.raises(ValueError, match="Radius"):
        CircularSector(radius, 90)


@pytest.mark.parametrize("angle_degrees", [-1, 0, 361, float("nan"), float("inf")])
def test_sector_rejects_invalid_angle(angle_degrees):
    with pytest.raises(ValueError, match="Angle"):
        CircularSector(2, angle_degrees)


@pytest.mark.parametrize("radius, angle_degrees", [("2", 90), (2, None)])
def test_sector_rejects_non_numeric_dimensions(radius, angle_degrees):
    with pytest.raises(TypeError, match="numeric"):
        CircularSector(radius, angle_degrees)


def test_sector_adds_area_to_another_figure(create_rectangle):
    assert CircularSector(2, 90).add_area(create_rectangle) == pytest.approx(pi + 2)


def test_sectors_use_both_dimensions_for_equality_and_hashing():
    sector = CircularSector(2, 90)
    equal_sector = CircularSector(2, 90)
    assert sector == equal_sector
    assert hash(sector) == hash(equal_sector)
    assert sector != CircularSector(2, 180)
    assert sector != CircularSector(1, 360)


def test_sectors_compare_by_area():
    smaller = CircularSector(3, 30)
    larger = CircularSector(2, 180)
    equal_area = CircularSector(1, 360)
    assert smaller < larger
    assert larger > smaller
    assert CircularSector(2, 90) <= equal_area
    assert equal_area >= CircularSector(2, 90)
