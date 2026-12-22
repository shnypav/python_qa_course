from math import inf, nan, pi, sqrt

import pytest

from ..src.CircularSegment import CircularSegment
from ..src.Semicircle import Semicircle

pytestmark = pytest.mark.usefixtures("log_test_case")


@pytest.mark.parametrize(
    "radius, angle, expected_area, expected_perimeter",
    [
        (2, 90, pi - 2, pi + 2 * sqrt(2)),
        (6, 60, 6 * pi - 9 * sqrt(3), 2 * pi + 6),
        (2, 270, 3 * pi + 2, 3 * pi + 2 * sqrt(2)),
    ],
)
def test_circular_segment_area_and_perimeter_with_arc_and_chord(
    radius, angle, expected_area, expected_perimeter
):
    figure = CircularSegment(radius, angle)

    assert (figure.radius, figure.angle, figure.area, figure.perimeter) == pytest.approx(
        (radius, angle, expected_area, expected_perimeter)
    )


def test_circular_segment_of_180_degrees_matches_semicircle():
    segment = CircularSegment(3, 180)
    semicircle = Semicircle(3)

    assert (segment.area, segment.perimeter) == pytest.approx(
        (semicircle.area, semicircle.perimeter)
    )


def test_circular_segment_has_name():
    assert CircularSegment(2, 45).name == "CircularSegment"


@pytest.mark.parametrize("attribute", ["radius", "angle", "area", "perimeter"])
def test_circular_segment_measurements_are_read_only(attribute):
    figure = CircularSegment(2, 45)
    with pytest.raises(AttributeError):
        setattr(figure, attribute, 3)


@pytest.mark.parametrize("radius", [0, -1, inf, nan])
def test_circular_segment_rejects_radius_that_is_not_positive_and_finite(radius):
    with pytest.raises(ValueError, match="Radius should be positive and finite"):
        CircularSegment(radius, 45)


@pytest.mark.parametrize("angle", [0, -45, 360, 400, nan])
def test_circular_segment_rejects_angle_outside_0_to_360_degrees(angle):
    with pytest.raises(ValueError, match="Angle should be between 0 and 360 degrees"):
        CircularSegment(2, angle)


@pytest.mark.parametrize("radius, angle", [("2", 45), (2, "45")])
def test_circular_segment_rejects_non_numeric_radius_and_angle(radius, angle):
    with pytest.raises(TypeError, match="Radius and angle should be numeric"):
        CircularSegment(radius, angle)


def test_circular_segment_adds_its_area_to_a_rectangle(create_rectangle):
    assert CircularSegment(2, 90).add_area(create_rectangle) == pytest.approx(pi)
