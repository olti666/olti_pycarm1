def greet(emri):
    print(f"Hello {emri}!")

studenti1='Olti'
students=['Olti','ernesi','edlira','drini','syari',]

for student in students:
    greet(student)

print("________"*3)

def power(nr:int, pow:int)->int:
    return nr**pow

result =power(pow=3,nr=5)
print(result)

def rectangle_area(a:float,b:float)->float:
    area = a*b
    return round(area,2)

print("Siperfaqja e drejtkendeshit eshte: ",rectangle_area(10.0,4.5)," njesi katrore")

def circle_area(radius):
    global pi
    pi=3.14
    return pi*(radius**2)

    rrethi1=circle_area(10.33)
    print("Vlera e konstante pi eshte: ",pi)
    print(rrethi1)

def trekendeshi_area(a: float, b: float) -> float:
    area = (a*b) / 2
    return round(area,2)

print("Siperfaqja e trekendeshit eshte: ",
          trekendeshi_area(8.0, 5.0),
          " njesi katrore")
