from math import radians

from ..src.Figure import Figure
from .logging_config import logger


class Sector(Figure):
    name = "Sector"

    def __init__(self, radius, angle):
        if not isinstance(radius, (int, float)):
            logger.error("Sector radius must be numeric: %r", radius)
            raise TypeError("Sector radius should be numeric")
        if radius <= 0:
            logger.error("Sector radius must be positive: %r", radius)
            raise ValueError("Sector radius should be > 0")
        if not isinstance(angle, (int, float)):
            logger.error("Sector angle must be numeric: %r", angle)
            raise TypeError("Sector angle should be numeric")
        if angle <= 0 or angle >= 360:
            logger.error("Sector angle must be between 0 and 360 degrees exclusive: %r", angle)
            raise ValueError("Sector angle should be > 0 and < 360")

        self._radius = radius
        self._angle = angle
        logger.info("Created %s", self)

    @property
    def radius(self):
        return self._radius

    @property
    def angle(self):
        """Central angle in degrees."""
        return self._angle

    @property
    def arc_length(self):
        return self.radius * radians(self.angle)

    @property
    def area(self):
        area = self.radius ** 2 * radians(self.angle) / 2
        logger.debug("Calculated %s area: %s", self, area)
        return area

    @property
    def perimeter(self):
        perimeter = 2 * self.radius + self.arc_length
        logger.debug("Calculated %s perimeter: %s", self, perimeter)
        return perimeter

    def _params(self):
        return (self.radius, self.angle)

    def __str__(self):
        return f"{self.name}(radius={self.radius}, angle={self.angle})"

    def __repr__(self):
        return self.__str__()

    def __eq__(self, other):
        if not isinstance(other, Sector):
            return False
        return self._params() == other._params()

    def __hash__(self):
        return hash(self._params())

    def _check_comparable(self, other):
        if not isinstance(other, Sector):
            logger.error("Cannot compare Sector with %s", type(other).__name__)
            raise TypeError("Cannot compare Sector with non-Sector object")

    def __lt__(self, other):
        self._check_comparable(other)
        return self.area < other.area

    def __gt__(self, other):
        self._check_comparable(other)
        return self.area > other.area

    def __le__(self, other):
        self._check_comparable(other)
        return self.area <= other.area

    def __ge__(self, other):
        self._check_comparable(other)
        return self.area >= other.area

    def add_area(self, figure):
        if not hasattr(figure, "area"):
            logger.error("Cannot add Sector area to invalid object: %r", figure)
            raise ValueError(f"Cannot add area of {figure} - it's not a valid figure")
        total = self.area + figure.area
        logger.info("Added %s area %s to %s area %s: %s", self, self.area, figure, figure.area, total)
        return total
