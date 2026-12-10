from math import inf, radians

from .Figure import Figure
from .logging_config import logger


class CircularSector(Figure):
    """A circular sector with a central angle measured in degrees."""

    name = "CircularSector"

    def __init__(self, radius, angle_degrees):
        if not isinstance(radius, (int, float)) or not isinstance(angle_degrees, (int, float)):
            logger.error("CircularSector dimensions must be numeric: %r, %r", radius, angle_degrees)
            raise TypeError("Radius and angle should be numeric")
        if not 0 <= radius < inf:
            logger.error("Invalid CircularSector radius: %r", radius)
            raise ValueError("Radius should be finite and >= 0")
        if not 0 < angle_degrees <= 360:
            logger.error("Invalid CircularSector angle: %r", angle_degrees)
            raise ValueError("Angle should be > 0 and <= 360 degrees")

        self._radius = radius
        self._angle_degrees = angle_degrees
        logger.info("Created %s", self)

    @property
    def radius(self):
        return self._radius

    @property
    def angle_degrees(self):
        return self._angle_degrees

    @property
    def arc_length(self):
        return radians(self.angle_degrees) * self.radius

    @property
    def area(self):
        area = (self.arc_length / 2) * self.radius
        logger.debug("Calculated %s area: %s", self, area)
        return area

    @property
    def perimeter(self):
        perimeter = self.arc_length
        if self.angle_degrees < 360:
            perimeter += 2 * self.radius
        logger.debug("Calculated %s perimeter: %s", self, perimeter)
        return perimeter

    def __str__(self):
        return f"{self.name}(radius={self.radius}, angle_degrees={self.angle_degrees})"

    __repr__ = __str__

    def __eq__(self, other):
        if not isinstance(other, CircularSector):
            return NotImplemented
        return (self.radius, self.angle_degrees) == (other.radius, other.angle_degrees)

    def __hash__(self):
        return hash((self.radius, self.angle_degrees))

    def __lt__(self, other):
        if not isinstance(other, CircularSector):
            return NotImplemented
        return self.area < other.area

    def __le__(self, other):
        if not isinstance(other, CircularSector):
            return NotImplemented
        return self.area <= other.area
