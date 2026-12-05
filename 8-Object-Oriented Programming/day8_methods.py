"""Demonstrate instance methods, class methods, and static methods."""

import math


class Circle:
    """Represent a circle and provide useful calculations."""

    unit = "units"

    def __init__(self, radius: float) -> None:
        if not self.is_valid_radius(radius):
            raise ValueError("Radius must be a positive number.")
        self.radius = float(radius)

    def area(self) -> float:
        """Calculate the area using this object's radius."""
        return math.pi * self.radius**2

    def circumference(self) -> float:
        """Calculate the circumference using this object's radius."""
        return 2 * math.pi * self.radius

    @classmethod
    def from_diameter(cls, diameter: float) -> "Circle":
        """Create a circle when its diameter is known."""
        if not cls.is_valid_radius(diameter):
            raise ValueError("Diameter must be a positive number.")
        return cls(diameter / 2)

    @staticmethod
    def is_valid_radius(value: float) -> bool:
        """Return whether a value can be used as a positive radius."""
        return (
            isinstance(value, (int, float))
            and not isinstance(value, bool)
            and math.isfinite(value)
            and value > 0
        )


def main() -> None:
    circle = Circle(5)
    circle_from_diameter = Circle.from_diameter(10)

    print(f"Radius: {circle.radius} {Circle.unit}")
    print(f"Area: {circle.area():.2f} square {Circle.unit}")
    print(f"Circumference: {circle.circumference():.2f} {Circle.unit}")
    print(f"Created from diameter: radius = {circle_from_diameter.radius}")
    print(f"Is radius 0 valid? {Circle.is_valid_radius(0)}")


if __name__ == "__main__":
    main()
