nr=int("42")
print(type(nr))

print(bool(21))

#z=int("a3b9c") nuk funksionon
print(type(float("52.5")))


name=input("Enter your name:\n")
age=int(input(f"Please enter your age Mr./Ms. {name}:\n"))
print(age)

try:
    print(50/0)
except ZeroDivisionError as e:
    print('Ka ndodhur nje gabim gjate ekzekutimit')
def pjesetimi(a, b):
    try:
        print(a/b)

    except Exception as e:
        print('ka ndodhur nje gabim:', e.args)

    else:
        print('operacioni u krye me sukses')

    finally:
        print('programi perfundoi')


pjesetimi(20, 0)

try:
    with open('./xyz.py') as o:
        result=o.readlines()
        print(result)
        o.close()
except FileNotFoundError as e:
    print('File nuk u gjet')
finally:
    o.close()