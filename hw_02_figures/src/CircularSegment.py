from math import inf, radians, sin

from .Figure import Figure
from .logging_config import logger


class CircularSegment(Figure):
    """The part of a circle between an arc and its chord."""

    name = "CircularSegment"

    def __init__(self, radius, angle):
        """The angle is the central angle of the arc in degrees."""
        if not all(isinstance(value, (int, float)) for value in (radius, angle)):
            logger.error("Non-numeric CircularSegment radius or angle: %r, %r", radius, angle)
            raise TypeError("Radius and angle should be numeric")
        if not 0 < radius < inf:
            logger.error("Invalid CircularSegment radius: %r", radius)
            raise ValueError("Radius should be positive and finite")
        if not 0 < angle < 360:
            logger.error("Invalid CircularSegment angle: %r", angle)
            raise ValueError("Angle should be between 0 and 360 degrees, exclusive")

        self._radius = radius
        self._angle = angle
        logger.info("Created CircularSegment with radius=%s, angle=%s", radius, angle)

    @property
    def radius(self):
        return self._radius

    @property
    def angle(self):
        return self._angle

    @property
    def area(self):
        angle = radians(self.angle)
        return self.radius ** 2 * (angle - sin(angle)) / 2

    @property
    def perimeter(self):
        angle = radians(self.angle)
        arc = self.radius * angle
        chord = 2 * self.radius * sin(angle / 2)
        return arc + chord
