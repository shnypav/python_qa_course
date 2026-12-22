from math import inf, pi

from .Figure import Figure
from .logging_config import logger


class CircularSector(Figure):
    name = "CircularSector"

    def __init__(self, radius, angle):
        """The angle is in degrees."""
        if not all(isinstance(value, (int, float)) for value in (radius, angle)):
            logger.error("Non-numeric CircularSector radius or angle: %r, %r", radius, angle)
            raise TypeError("Radius and angle should be numeric")
        if not 0 < radius < inf:
            logger.error("Invalid CircularSector radius: %r", radius)
            raise ValueError("Radius should be positive and finite")
        if not 0 < angle < 360:
            logger.error("Invalid CircularSector angle: %r", angle)
            raise ValueError("Angle should be between 0 and 360 degrees, exclusive")

        self._radius = radius
        self._angle = angle
        logger.info("Created CircularSector with radius=%s, angle=%s", radius, angle)

    @property
    def radius(self):
        return self._radius

    @property
    def angle(self):
        return self._angle

    @property
    def area(self):
        return pi * self.radius ** 2 * self.angle / 360

    @property
    def perimeter(self):
        return pi * self.radius * self.angle / 180 + 2 * self.radius
