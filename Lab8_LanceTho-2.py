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
    
def validate_input(prompt: str) -> float:
    """Keeps prompting the user to enter a positive number

    Args:
        prompt (str): The message asking the user to enter a number

    Returns:
        float: The positive number that the user input
    """
    is_positive: bool = False
    while not is_positive:
        user_input: float = float(input(prompt))
        if user_input <= 0:
            print(f"Invalid number. Please enter a positive number")
            continue
        is_positive = True
    return user_input

if __name__ == "__main__":
    while True:
        is_valid_input: bool = False
        display_menu()
        user_input: int = int(input("Enter your choice (1-5): "))
        match user_input:
            case 1:
                radius: float = validate_input("Enter the radius of the circle: ")
                print(f"The area of the cirlce is: {circle_area(radius):.3f}") 
            case 2:
                radius: float = validate_input("Enter the radius of the circle: ")
                print(f"The circumference of the cirlce is: {circumference(radius):.3f}")
            
            case 3:
                width: float = validate_input("Enter the width of the rectangle: ")
                is_valid_input = False
                height: float = validate_input("Enter the height of the rectangle: ")
                print(f"The area of the rectangle is {rectangle_area(width,height):.2f}")
            
            case 4:
                width: float = validate_input("Enter the width of the rectangle: ")
                is_valid_input = False
                height: float = validate_input("Enter the height of the rectangle: ")
                print(f"The perimeter of the rectangle is {perimeter(width,height):.2f}")
            
            case 5:
                print(f"Goodbye!")
                break
            
            case _:
                print(f"Error: Invalid option")