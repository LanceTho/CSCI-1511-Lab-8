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

def display_menu() -> None:
    print(f"Geometry Calculator")
    print(f"-------------------")
    print(f"1. Calculate Circle Area")
    print(f"2. Calculate Circle Circumference")
    print(f"3. Calculate Rectangle Area")
    print(f"4. Calculate Rectangle Perimeter")
    print(f"5. Exit")
    
if __name__ == "__main__":
    display_menu()