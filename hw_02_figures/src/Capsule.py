from math import inf, pi

from .Figure import Figure


class Capsule(Figure):
    """A rectangle with a semicircle at each end."""

    name = "Capsule"

    def __init__(self, straight_length, radius):
        if not isinstance(straight_length, (int, float)) or not isinstance(radius, (int, float)):
            raise TypeError("Capsule dimensions should be numeric")
        if not (0 < straight_length < inf and 0 < radius < inf):
            raise ValueError("Capsule dimensions should be positive and finite")
        self._straight_length = straight_length
        self._radius = radius

    @property
    def straight_length(self):
        return self._straight_length

    @property
    def radius(self):
        return self._radius

    @property
    def area(self):
        return 2 * self.radius * self.straight_length + pi * self.radius ** 2

    @property
    def perimeter(self):
        return 2 * self.straight_length + 2 * pi * self.radius

    def __repr__(self):
        return f"{self.name}(straight_length={self.straight_length}, radius={self.radius})"
