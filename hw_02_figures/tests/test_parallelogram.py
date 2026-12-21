from math import inf, nan

import pytest

from ..src.Parallelogram import Parallelogram

pytestmark = pytest.mark.usefixtures("log_test_case")


@pytest.mark.parametrize(
    "base, side, height, area, perimeter",
    [
        pytest.param(6, 5, 4, 24, 22, id="oblique"),
        pytest.param(3.5, 2.5, 2, 7, 12, id="fractional"),
        pytest.param(6, 5, 5, 30, 22, id="rectangle"),
    ],
)
def test_parallelogram_uses_height_for_area_and_adjacent_side_for_perimeter(
    base, side, height, area, perimeter
):
    figure = Parallelogram(base, side, height)

    assert (
        figure.base, figure.side, figure.height, figure.area, figure.perimeter
    ) == pytest.approx((base, side, height, area, perimeter))


def test_parallelogram_rejects_non_numeric_dimensions():
    with pytest.raises(TypeError, match="dimensions should be numeric"):
        Parallelogram("6", 5, 4)


@pytest.mark.parametrize(
    "dimensions",
    [
        pytest.param((0, 5, 4), id="zero-base"),
        pytest.param((6, 5, -1), id="negative-height"),
        pytest.param((6, inf, 4), id="infinite-side"),
        pytest.param((nan, 5, 4), id="nan-base"),
    ],
)
def test_parallelogram_requires_positive_finite_lengths(dimensions):
    with pytest.raises(ValueError, match="dimensions should be positive and finite"):
        Parallelogram(*dimensions)


def test_parallelogram_rejects_height_longer_than_the_adjacent_side():
    with pytest.raises(ValueError, match="height cannot exceed the adjacent side"):
        Parallelogram(6, 3, 4)


def test_parallelogram_adds_its_area_to_another_figure(create_rectangle):
    assert Parallelogram(6, 5, 4).add_area(create_rectangle) == 26
