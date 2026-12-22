from math import inf, nan, pi

import pytest

from ..src.Stadium import Stadium

pytestmark = pytest.mark.usefixtures("log_test_case")


@pytest.mark.parametrize(
    "radius, length, expected_area, expected_perimeter",
    [
        (2, 5, 4 * pi + 20, 4 * pi + 10),
        (1.5, 0.5, 2.25 * pi + 1.5, 3 * pi + 1),
    ],
)
def test_stadium_area_and_perimeter_with_semicircular_ends(
    radius, length, expected_area, expected_perimeter
):
    figure = Stadium(radius, length)

    assert (figure.radius, figure.length, figure.area, figure.perimeter) == pytest.approx(
        (radius, length, expected_area, expected_perimeter)
    )


def test_stadium_has_name():
    assert Stadium(2, 5).name == "Stadium"


@pytest.mark.parametrize("attribute", ["radius", "length", "area", "perimeter"])
def test_stadium_measurements_are_read_only(attribute):
    figure = Stadium(2, 5)
    with pytest.raises(AttributeError):
        setattr(figure, attribute, 3)


@pytest.mark.parametrize("invalid", [0, -1, inf, nan])
def test_stadium_rejects_dimensions_that_are_not_positive_and_finite(invalid):
    with pytest.raises(ValueError, match="Stadium dimensions should be positive and finite"):
        Stadium(invalid, 5)
    with pytest.raises(ValueError, match="Stadium dimensions should be positive and finite"):
        Stadium(2, invalid)


@pytest.mark.parametrize("radius, length", [("2", 5), (2, "5")])
def test_stadium_rejects_non_numeric_dimensions(radius, length):
    with pytest.raises(TypeError, match="Stadium dimensions should be numeric"):
        Stadium(radius, length)


def test_stadium_adds_its_area_to_a_rectangle(create_rectangle):
    assert Stadium(2, 5).add_area(create_rectangle) == pytest.approx(4 * pi + 22)
