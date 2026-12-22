from math import pi

import pytest

from ..src.QuarterCircle import QuarterCircle

pytestmark = pytest.mark.usefixtures("log_test_case")


@pytest.mark.parametrize(
    "radius, expected_area, expected_perimeter",
    [
        (0, 0, 0),
        (2, pi, pi + 4),
        (2.5, 1.5625 * pi, 1.25 * pi + 5),
    ],
)
def test_quarter_circle_area_and_perimeter_with_both_radii(
    radius, expected_area, expected_perimeter
):
    figure = QuarterCircle(radius)

    assert (figure.radius, figure.area, figure.perimeter) == pytest.approx(
        (radius, expected_area, expected_perimeter)
    )


def test_quarter_circle_has_name():
    assert QuarterCircle(2).name == "QuarterCircle"


@pytest.mark.parametrize("attribute", ["radius", "area", "perimeter"])
def test_quarter_circle_measurements_are_read_only(attribute):
    figure = QuarterCircle(2)
    with pytest.raises(AttributeError):
        setattr(figure, attribute, 3)


@pytest.mark.parametrize("radius, error", [(-1, ValueError), ("2", TypeError)])
def test_quarter_circle_rejects_negative_and_non_numeric_radii(radius, error):
    with pytest.raises(error):
        QuarterCircle(radius)


def test_quarter_circle_adds_its_area_to_a_rectangle(create_rectangle):
    assert QuarterCircle(2).add_area(create_rectangle) == pytest.approx(pi + 2)
