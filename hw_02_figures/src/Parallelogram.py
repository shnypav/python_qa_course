from math import inf

from .Figure import Figure
from .logging_config import logger


class Parallelogram(Figure):
    name = "Parallelogram"

    def __init__(self, base, side, height):
        dimensions = (base, side, height)
        if not all(isinstance(dimension, (int, float)) for dimension in dimensions):
            logger.error("Non-numeric parallelogram dimensions: %r", dimensions)
            raise TypeError("Parallelogram dimensions should be numeric")
        if not all(0 < dimension < inf for dimension in dimensions):
            logger.error("Invalid parallelogram lengths: %r", dimensions)
            raise ValueError("Parallelogram dimensions should be positive and finite")
        if height > side:
            logger.error("Parallelogram height %r exceeds side %r", height, side)
            raise ValueError("Parallelogram height cannot exceed the adjacent side")

        self._base = base
        self._side = side
        self._height = height
        logger.info("Created Parallelogram with base=%s, side=%s, height=%s", base, side, height)

    @property
    def base(self):
        return self._base

    @property
    def side(self):
        return self._side

    @property
    def height(self):
        return self._height

    @property
    def area(self):
        return self.base * self.height

    @property
    def perimeter(self):
        return 2 * (self.base + self.side)
