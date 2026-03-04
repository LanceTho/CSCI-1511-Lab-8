"""
circle.py
Lance Thongsavanh
Create 2 functions to calculate area and circumference
3/2/2026
"""
import math

#calculates the area based on the radius
def area(radius: float):
    return math.pi * (radius * radius)

#calculates the circumference based on the radius
def circumference(radius: float):
    return 2 * math.pi * radius

if __name__ == "__main__":
    print(f"The area of a circle with a radius of 5 is: {area(5):.3f}")
    print(f"The circumference of a circle with a radius of 5 is: {circumference(5):.3f}")