"""
rectangle.py
Lance Thongsavanh
Create 2 functions that calculate area and perimeter
3/2/2026
"""

#calculates the area based on the width and height
def area(width: float, height: float):
    return width * height

#calculates the perimeter based on the width and height
def perimeter(width: float, height: float):
    return (2 * width) + (2 * height)

if __name__ == "__main__":
    print(f"The area of a rectangle with a width of 5 and a height of 3 is: {area(5,3):.2f}")
    print(f"The perimeter of a rectangle with a width of 5 and a height of 3 is: {perimeter(5,3):.2f}")