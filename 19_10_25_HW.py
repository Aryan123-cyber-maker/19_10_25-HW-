import math

class Shape:
    def area(self):
        print("Area formula not defined")

class Rectangle(Shape):
    def __init__(self, length, width):
        self.length = length
        self.width = width

    def area(self):
        area = self.length * self.width
        print(f"Rectangle area ({self.length} × {self.width}) = {area}")

class Circle(Shape):
    def __init__(self, radius):
        self.radius = radius

    def area(self):
        area = math.pi * self.radius ** 2
        print(f"Circle area (π × {self.radius}²) = {area:.4f}")

if __name__ == "__main__":
    rect = Rectangle(5, 3)
    rect.area()

    circ = Circle(6.7)
    circ.area()

    
    s = Shape()
    s.area()