from math import inf, nan, pi

import pytest

from ..src.CircularSector import CircularSector
from ..src.QuarterCircle import QuarterCircle
from ..src.Semicircle import Semicircle

pytestmark = pytest.mark.usefixtures("log_test_case")


@pytest.mark.parametrize(
    "radius, angle, expected_area, expected_perimeter",
    [
        (6, 60, 6 * pi, 2 * pi + 12),
        (2, 270, 3 * pi, 3 * pi + 4),
        (1.5, 22.5, 0.140625 * pi, 0.1875 * pi + 3),
    ],
)
def test_circular_sector_area_and_perimeter_with_both_radii(
    radius, angle, expected_area, expected_perimeter
):
    figure = CircularSector(radius, angle)

    assert (figure.radius, figure.angle, figure.area, figure.perimeter) == pytest.approx(
        (radius, angle, expected_area, expected_perimeter)
    )


@pytest.mark.parametrize("angle, figure_class", [(90, QuarterCircle), (180, Semicircle)])
def test_circular_sector_matches_quarter_circle_and_semicircle(angle, figure_class):
    sector = CircularSector(3, angle)
    figure = figure_class(3)

    assert (sector.area, sector.perimeter) == pytest.approx((figure.area, figure.perimeter))


def test_circular_sector_has_name():
    assert CircularSector(2, 45).name == "CircularSector"


@pytest.mark.parametrize("attribute", ["radius", "angle", "area", "perimeter"])
def test_circular_sector_measurements_are_read_only(attribute):
    figure = CircularSector(2, 45)
    with pytest.raises(AttributeError):
        setattr(figure, attribute, 3)


@pytest.mark.parametrize("radius", [0, -1, inf, nan])
def test_circular_sector_rejects_radius_that_is_not_positive_and_finite(radius):
    with pytest.raises(ValueError, match="Radius should be positive and finite"):
        CircularSector(radius, 45)


@pytest.mark.parametrize("angle", [0, -45, 360, 400, nan])
def test_circular_sector_rejects_angle_outside_0_to_360_degrees(angle):
    with pytest.raises(ValueError, match="Angle should be between 0 and 360 degrees"):
        CircularSector(2, angle)


@pytest.mark.parametrize("radius, angle", [("2", 45), (2, "45")])
def test_circular_sector_rejects_non_numeric_radius_and_angle(radius, angle):
    with pytest.raises(TypeError, match="Radius and angle should be numeric"):
        CircularSector(radius, angle)


def test_circular_sector_adds_its_area_to_a_rectangle(create_rectangle):
    assert CircularSector(6, 60).add_area(create_rectangle) == pytest.approx(6 * pi + 2)
