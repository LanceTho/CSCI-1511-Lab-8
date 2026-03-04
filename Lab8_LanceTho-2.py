"""
Lab8_LanceTho-2.py
Lance Thongsavanh
Create a menu-driven program that calculates the area and perimeter/circumference of circles and rectangles by importing functions from separate modules.
3/2/2026
"""
#import circle.py and rectangle.py
from circle import area as circle_area
from circle import circumference
from rectangle import area as rectangle_area
from rectangle import perimeter

#aliases are necessary when importing circle and rectangle because they share a function name that are different from each other
if __name__ == "__main__":
    print(f"The area of a circle with a radius of 5 is: {circle_area(5):.3f}")
    print(f"The circumference of a circle with a radius of 5 is: {circumference(5):.3f}")
    print(f"The area of a rectangle with a width of 5 and a height of 3 is: {rectangle_area(5,3):.2f}")
    print(f"The perimeter of a rectangle with a width of 5 and a height of 3 is: {perimeter(5,3):.2f}")