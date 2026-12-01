class Person:
    def __init__(self, name, age, gender, height, weight):
        self.name=name
        self.age=age
        self.gender=gender
        self.height=height
        self.weight=weight

    def walk(self):
        print('A person can walk with a velocity of 5km/h approximately!')

    def eat(self):
        print('A person should eat three times a day!')
        self.weight+=0.5

    def sleep(self):
        print('A person should sleep about 8 hours a day!')
        self.height+=0.05

p1=Person('Olti',16,'Male',181,57.5)
p1.walk()
print(p1.weight)
p1.eat()
print(p1.weight)
