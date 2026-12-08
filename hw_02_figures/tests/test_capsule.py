from math import inf, nan, pi

import pytest

from ..src.Capsule import Capsule
from ..src.Figure import Figure


def test_capsule_area_includes_rectangle_and_both_semicircles():
    assert Capsule(5, 2).area == pytest.approx(20 + 4 * pi)


def test_capsule_perimeter_includes_straight_sides_and_both_arcs():
    assert Capsule(5, 2).perimeter == pytest.approx(10 + 4 * pi)


def test_capsule_exposes_its_dimensions():
    capsule = Capsule(5.5, 2.5)

    assert capsule.straight_length == 5.5
    assert capsule.radius == 2.5


@pytest.mark.parametrize("straight_length, radius", [("5", 2), (5, None)])
def test_capsule_rejects_non_numeric_dimensions(straight_length, radius):
    with pytest.raises(TypeError, match="dimensions should be numeric"):
        Capsule(straight_length, radius)


@pytest.mark.parametrize("dimension", [0, -1, inf, nan])
@pytest.mark.parametrize("dimension_name", ["straight_length", "radius"])
def test_capsule_rejects_non_positive_or_non_finite_dimensions(dimension, dimension_name):
    dimensions = {"straight_length": 5, "radius": 2}
    dimensions[dimension_name] = dimension

    with pytest.raises(ValueError, match="dimensions should be positive and finite"):
        Capsule(**dimensions)


def test_capsule_adds_its_area_to_another_figure(create_rectangle):
    capsule = Capsule(5, 2)

    assert isinstance(capsule, Figure)
    assert capsule.add_area(create_rectangle) == pytest.approx(22 + 4 * pi)
