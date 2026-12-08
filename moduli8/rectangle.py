class Rectangle:
    def __init__(self, length, width):
        self.length = length
        self.width = width

    def calculate_area(self):
        return self.length * self.width

    def calculate_perimeter(self):
        return 2 * (self.length + self.width)


r1 = Rectangle(length=13, width=8)
print(r1.calculate_perimeter())
print(r1.calculate_area())
