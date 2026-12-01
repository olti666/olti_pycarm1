class Car:
    def __init__(self, brand, model, year, color, fuel):
        self.brand = brand
        self.model = model
        self.year = year
        self.color = color
        self.fuel = fuel

    def drive(self):
        print('A car can drive on the road')

    def refuel(self):
        print('The car is being refueled')
        self.fuel += 10

    def age(self):
        print('The car gets one year older')
        self.year -= 1


c1 = Car('BMW', 'M4', 2022, 'Black', 40)

c1.drive()
print(c1.fuel)

c1.refuel()
print(c1.fuel)
