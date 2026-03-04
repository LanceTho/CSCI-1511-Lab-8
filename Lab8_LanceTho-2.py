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
    while True:
        display_menu()
        user_input: int = int(input("Enter your choice (1-5): "))
        match user_input:
            case 1:
                radius: float = float(input("Enter the radius of the circle: "))
                print(f"The area of the cirlce is: {circle_area(radius):.3f}")
            case 2:
                radius: float = float(input("Enter the radius of the circle: "))
                print(f"The circumference of the cirlce is: {circumference(radius):.3f}")
            case 3:
                width: float = float(input("Enter the width of the rectangle: "))
                height: float = float(input("Enter the height of the rectangle: "))
                print(f"The area of the rectangle is {rectangle_area(width,height):.2f}")
            case 4:
                width: float = float(input("Enter the width of the rectangle: "))
                height: float = float(input("Enter the height of the rectangle: "))
                print(f"The perimeter of the rectangle is {perimeter(width,height):.2f}")
            case 5:
                print(f"Goodbye!")
                break
            case _:
                print(f"Error: Invalid option")