"""
rectangle.py
Lance Thongsavanh
Create 2 functions that calculate area and perimeter
3/4/2026
"""

#calculates the area based on the width and height
def area(width: float, height: float) -> float:
    """Calculates the area of a rectangle based on the given width and height

    Args:
        width (float): The width of the rectangle
        height (float): The height of the rectangle

    Returns:
        float: The area of the rectangle
    """
    return width * height

#calculates the perimeter based on the width and height
def perimeter(width: float, height: float) -> float:
    """Calculates the perimeter of a rectangle based on the given width and height

    Args:
        width (float): The width of the rectangle
        height (float): The height of the rectangle

    Returns:
        float: The perimeter of the rectangle
    """
    return (2 * width) + (2 * height)

if __name__ == "__main__":
    print(f"The area of a rectangle with a width of 5 and a height of 3 is: {area(5,3):.2f}")
    print(f"The perimeter of a rectangle with a width of 5 and a height of 3 is: {perimeter(5,3):.2f}")