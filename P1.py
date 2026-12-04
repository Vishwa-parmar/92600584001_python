
try:
    a = 10 / 0
except ZeroDivisionError:
    print("Cannot divide by zero")

try:
    num = int("hello")
except ValueError:
    print("Invalid value")

try:
    result = 10 + "20"
except TypeError:
    print("Invalid data type")

try:
    a = [10, 20, 30]
    print(a[5])
except IndexError:
    print("Index out of range")

try:
    print(x)
except NameError:
    print("Variable is not defined")
