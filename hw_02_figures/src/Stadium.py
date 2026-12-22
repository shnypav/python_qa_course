from math import inf, pi

from .Figure import Figure
from .logging_config import logger


class Stadium(Figure):
    """A rectangle with a semicircle on each short end."""

    name = "Stadium"

    def __init__(self, radius, length):
        dimensions = (radius, length)
        if not all(isinstance(dimension, (int, float)) for dimension in dimensions):
            logger.error("Non-numeric Stadium dimensions: %r", dimensions)
            raise TypeError("Stadium dimensions should be numeric")
        if not all(0 < dimension < inf for dimension in dimensions):
            logger.error("Invalid Stadium dimensions: %r", dimensions)
            raise ValueError("Stadium dimensions should be positive and finite")

        self._radius = radius
        self._length = length
        logger.info("Created Stadium with radius=%s, length=%s", radius, length)

    @property
    def radius(self):
        return self._radius

    @property
    def length(self):
        return self._length

    @property
    def area(self):
        return pi * self.radius ** 2 + 2 * self.radius * self.length

    @property
    def perimeter(self):
        return 2 * pi * self.radius + 2 * self.length
