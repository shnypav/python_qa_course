import logging
import operator
from math import pi

import pytest

from ..src.Circle import Circle
from ..src.Figure import Figure
from ..src.Sector import Sector

pytestmark = pytest.mark.usefixtures("log_test_case")

INVALID_CONSTRUCTIONS = [
    (("2", 90), TypeError, "Sector radius should be numeric"),
    ((None, 90), TypeError, "Sector radius should be numeric"),
    (([2], 90), TypeError, "Sector radius should be numeric"),
    ((0, 90), ValueError, "Sector radius should be > 0"),
    ((-1, 90), ValueError, "Sector radius should be > 0"),
    ((-0.5, 90), ValueError, "Sector radius should be > 0"),
    ((2, "90"), TypeError, "Sector angle should be numeric"),
    ((2, None), TypeError, "Sector angle should be numeric"),
    ((2, [90]), TypeError, "Sector angle should be numeric"),
    ((2, 0), ValueError, "Sector angle should be > 0 and < 360"),
    ((2, -30), ValueError, "Sector angle should be > 0 and < 360"),
    ((2, 360), ValueError, "Sector angle should be > 0 and < 360"),
    ((2, 360.0), ValueError, "Sector angle should be > 0 and < 360"),
    ((2, 400), ValueError, "Sector angle should be > 0 and < 360"),
]


def test_sector_keeps_radius_and_angle_it_was_created_with():
    sector = Sector(2, 90)

    assert sector.radius == 2
    assert sector.angle == 90


def test_sector_follows_figure_contract():
    sector = Sector(2, 90)

    assert isinstance(sector, Figure)
    assert sector.name == "Sector"
    assert isinstance(sector.area, (int, float))
    assert isinstance(sector.perimeter, (int, float))


@pytest.mark.parametrize(
    "params, expected_area",
    [
        ((2, 90), 3.141592653589793),
        ((3, 60), 4.71238898038469),
        ((1.5, 180), 3.5342917352885173),
        ((2, 270), 9.42477796076938),
    ],
)
def test_sector_area_is_radius_squared_times_angle_in_radians_over_two(params, expected_area):
    assert Sector(*params).area == pytest.approx(expected_area)


@pytest.mark.parametrize(
    "params, expected_perimeter",
    [
        ((2, 90), 7.141592653589793),
        ((3, 60), 9.141592653589793),
        ((1.5, 180), 7.71238898038469),
        ((2, 270), 13.42477796076938),
    ],
)
def test_sector_perimeter_is_two_radii_plus_arc_length(params, expected_perimeter):
    assert Sector(*params).perimeter == pytest.approx(expected_perimeter)


def test_sector_arc_length_is_radius_times_angle_in_radians():
    assert Sector(2, 90).arc_length == pytest.approx(pi)


@pytest.mark.parametrize("radius", [3, 2.5])
def test_half_circle_sector_has_half_circle_area_and_half_circumference_arc(radius):
    sector = Sector(radius, 180)
    circle = Circle(radius)

    assert sector.area == pytest.approx(circle.area / 2)
    assert sector.arc_length == pytest.approx(circle.perimeter / 2)


@pytest.mark.parametrize("attribute", ["radius", "angle", "arc_length", "area", "perimeter"])
def test_sector_properties_are_read_only(attribute):
    sector = Sector(2, 90)

    with pytest.raises(AttributeError):
        setattr(sector, attribute, 10)


@pytest.mark.parametrize("radius", ["2", None, [2]])
def test_create_sector_with_non_numeric_radius_raises_type_error(radius):
    with pytest.raises(TypeError, match="Sector radius should be numeric"):
        Sector(radius, 90)


@pytest.mark.parametrize("radius", [0, -1, -0.5])
def test_create_sector_with_non_positive_radius_raises_value_error(radius):
    with pytest.raises(ValueError, match="Sector radius should be > 0"):
        Sector(radius, 90)


@pytest.mark.parametrize("angle", ["90", None, [90]])
def test_create_sector_with_non_numeric_angle_raises_type_error(angle):
    with pytest.raises(TypeError, match="Sector angle should be numeric"):
        Sector(2, angle)


@pytest.mark.parametrize("angle", [0, -30, 360, 360.0, 400])
def test_create_sector_with_angle_outside_zero_to_360_exclusive_raises_value_error(angle):
    with pytest.raises(ValueError, match="Sector angle should be > 0 and < 360"):
        Sector(2, angle)


@pytest.mark.parametrize("angle", [0.5, 359.5, 45.5])
def test_create_sector_with_angle_inside_zero_to_360_exclusive_is_accepted(angle):
    sector = Sector(1, angle)

    assert sector.angle == angle
    assert sector.area > 0


@pytest.mark.parametrize(
    "params, error, message",
    [
        (("2", "90"), TypeError, "Sector radius should be numeric"),
        ((-1, 400), ValueError, "Sector radius should be > 0"),
    ],
)
def test_create_sector_with_both_arguments_invalid_reports_radius_error(params, error, message):
    with pytest.raises(error, match=message):
        Sector(*params)


@pytest.mark.parametrize("params, error, message", INVALID_CONSTRUCTIONS)
def test_rejected_sector_construction_logs_error(caplog, params, error, message):
    with caplog.at_level(logging.ERROR, logger="hw_02_figures"):
        with pytest.raises(error, match=message):
            Sector(*params)

    assert any(
        record.levelno == logging.ERROR and record.name == "hw_02_figures"
        for record in caplog.records
    )


def test_sector_str_and_repr_list_radius_and_angle():
    sector = Sector(2, 45.5)
    expected = "Sector(radius=2, angle=45.5)"

    assert str(sector) == expected
    assert repr(sector) == expected


def test_sectors_with_same_parameters_are_equal_and_hash_equally():
    sector1 = Sector(2, 90)
    sector2 = Sector(2, 90)

    assert sector1 == sector2
    assert hash(sector1) == hash(sector2)
    assert sector1 != Sector(3, 90)
    assert sector1 != Sector(2, 60)


def test_sector_is_not_equal_to_other_objects():
    assert Sector(2, 359) != Circle(2)
    assert (Sector(2, 90) == "x") is False
    assert (Sector(2, 90) == 3) is False


def test_sector_comparison_operators_compare_by_area():
    smaller = Sector(1, 90)
    larger = Sector(2, 90)
    same_area = Sector(4, 22.5)

    assert larger.area == pytest.approx(same_area.area)
    assert smaller < larger
    assert larger > smaller
    assert smaller <= larger
    assert larger >= smaller
    assert larger <= same_area
    assert larger >= same_area
    assert not larger < same_area
    assert not larger > same_area


@pytest.mark.parametrize("compare", [operator.lt, operator.gt, operator.le, operator.ge])
@pytest.mark.parametrize("other", [Circle(2), 5])
def test_sector_ordering_rejects_non_sectors(compare, other):
    with pytest.raises(TypeError, match="Cannot compare Sector with non-Sector object"):
        compare(Sector(2, 90), other)


def test_sector_add_area_with_sector_returns_sum_of_areas():
    sector1 = Sector(2, 90)
    sector2 = Sector(3, 60)

    assert sector1.add_area(sector2) == pytest.approx(sector1.area + sector2.area)


def test_sector_add_area_with_different_figure_returns_sum_of_areas(create_rectangle):
    sector = Sector(2, 90)

    assert sector.add_area(create_rectangle) == pytest.approx(sector.area + create_rectangle.area)


def test_sector_add_area_with_invalid_argument_raises_value_error():
    with pytest.raises(ValueError, match="^Cannot add area of"):
        Sector(2, 90).add_area("not a figure")
