from math import pi

from .Figure import Figure
from .logging_config import logger


class QuarterCircle(Figure):
    name = "QuarterCircle"

    def __init__(self, radius):
        if not isinstance(radius, (int, float)):
            logger.error("Non-numeric QuarterCircle radius: %r", radius)
            raise TypeError("Radius should be numeric")
        if radius < 0:
            logger.error("Negative QuarterCircle radius: %r", radius)
            raise ValueError("Radius should be >= 0")
        self._radius = radius
        logger.info("Created QuarterCircle with radius=%s", radius)

    @property
    def radius(self):
        return self._radius

    @property
    def area(self):
        return pi * self.radius ** 2 / 4

    @property
    def perimeter(self):
        return pi * self.radius / 2 + 2 * self.radius
