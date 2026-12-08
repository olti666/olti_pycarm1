class Vehicle:
    def __init__(self, color, year_of_production, brand):
        self.color = color
        self.year_of_production = year_of_production
        self.brand = brand

    def accelerate(self):
        return f"{self.brand} - Moves forward"


class ElectricCar(Vehicle):
    def __init__(self, color, year_of_production, brand, battery_capacity):
        super().__init__(color, year_of_production, brand)
        self.battery_capacity = battery_capacity

    def accelerate(self):
        print(f"{super().accelerate()}, powered by battery")


class SUV(Vehicle):
    def __init__(self, color, year_of_production, brand, is_4x4):
        super().__init__(color, year_of_production, brand)
        self.is_4x4 = is_4x4

    def accelerate(self):
        print(f"{super().accelerate()}, powered by diesel engine")


s1 = SUV('Black', 2020, 'BMW', True)
s2 = ElectricCar('White', 2025, 'Tesla', 71)
v1 = Vehicle('Red', 2015, 'VW')

print(v1.accelerate())
s1.accelerate()
s2.accelerate()