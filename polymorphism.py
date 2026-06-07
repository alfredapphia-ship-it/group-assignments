
class Rectangle:
    def __init__(self, length, width):
        self.length = length
        self.width = width

    def area(self):
        return self.length * self.width


class Square:
    def __init__(self, side):
        self.side = side

    def area(self):
        return self.side * self.side


def process_shape(shape):
    print("Area:", shape.area())


# Ask user
choice = input("Enter shape (rectangle/square): ").lower()

if choice == "rectangle":
    length = float(input("Enter length: "))
    width = float(input("Enter width: "))
    shape = Rectangle(length, width)

elif choice == "square":
    side = float(input("Enter side: "))
    shape = Square(side)

else:
    print("Invalid shape")
    shape = None


# Only process if valid
if shape:
    process_shape(shape)
