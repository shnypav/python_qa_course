from math import pi

import pytest

from ..src.Semicircle import Semicircle

pytestmark = pytest.mark.usefixtures("log_test_case")


@pytest.mark.parametrize(
    "radius, expected_area, expected_perimeter",
    [
        (0, 0, 0),
        (2, 2 * pi, 2 * pi + 4),
        (2.5, 3.125 * pi, 2.5 * pi + 5),
    ],
)
def test_semicircle_calculates_area_and_perimeter_with_diameter(
    radius, expected_area, expected_perimeter
):
    figure = Semicircle(radius)

    assert (figure.radius, figure.area, figure.perimeter) == pytest.approx(
        (radius, expected_area, expected_perimeter)
    )


@pytest.mark.parametrize(
    "radius, error", [(-1, ValueError), ("2", TypeError)]
)
def test_semicircle_rejects_negative_and_non_numeric_radii(radius, error):
    with pytest.raises(error):
        Semicircle(radius)


def test_semicircle_adds_its_area_to_another_figure(create_rectangle):
    assert Semicircle(2).add_area(create_rectangle) == pytest.approx(2 * pi + 2)
