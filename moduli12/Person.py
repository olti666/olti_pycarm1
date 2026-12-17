from abc import ABC, abstractmethod

class Person(ABC):

    def __init__(self, name, age, weight, height):
        self.name = name
        self.age = age
        self.__weight = weight
        self.__height = height

    @property
    def weight(self):
        return self.__weight

    @weight.setter
    def weight(self, value):
        self.__weight = value

    @property
    def height(self):
        return self.__height

    @height.setter
    def height(self, value):
        self.__height = value

    @abstractmethod
    def calculate_bmi(self):
        pass

    @abstractmethod
    def get_bmi_category(self):
        pass

    def print_info(self):
        print("\n--- PERSON INFORMATION ---")
        print("Name:", self.name)
        print("Age:", self.age)
        print("Weight:", self.weight, "kg")
        print("Height:", self.height, "m")
        print("BMI:", round(self.calculate_bmi(), 2))
        print("Category:", self.get_bmi_category())