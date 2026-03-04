"""
circle.py
Lance Thongsavanh
Create 2 functions to calculate area and circumference
3/2/2026
"""
import math

#calculates the area based on the radius
def area(radius: float) -> float:
    """Calculates the area of a circle based on the given radius

    Args:
        radius (float): The radius of the circle

    Returns:
        float: The area of the circle
    """
    return math.pi * (radius * radius)

#calculates the circumference based on the radius
def circumference(radius: float) -> float:
    """Calculates the circumference of a circle based on the given radius

    Args:
        radius (float): The radius of the circle

    Returns:
        float: The circumference of the circle
    """
    return 2 * math.pi * radius

if __name__ == "__main__":
    print(f"The area of a circle with a radius of 5 is: {area(5):.3f}")
    print(f"The circumference of a circle with a radius of 5 is: {circumference(5):.3f}")