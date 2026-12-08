print("Task-1")
def greet():
    print("Welcome to python programming!")
greet()
print()
print("Task-2")
name = input("Enter your name: ")
def greet_user(name):
    print(f"Hello, {name}! Welcome to python programming!")
greet_user(name)
print()
print("Task-3")
a1 = int(input("Enter first number: "))
b1 = int(input("Enter second number: "))
def add(a1, b1):
    sum = a1 + b1
    return sum
result = add(a1, b1)
print(result)
print()
print("Task-4")
square = int(input("Enter a number: "))
def square_number(square):
    sq = square ** 2
    return sq
print(square_number(square))
print()
print("Task-5")
n = int(input("Enter a number: "))
def even_odd(n):
    if n % 2 == 0:
        return "The number is even"
    else:
        return "The number is odd"
print(even_odd(n))
print()
print("Task-6")
a = int(input("Enter a number: "))
b = int(input("Enter another number: "))
c = int(input("Enter another number: "))
def find_max(a, b, c):
    max_num = max(a, b, c)
    return max_num
print(f"The largest number is: {find_max(a, b, c)}")
print()
print("Task-7")
celsius = float(input("Enter temperature in Celsius: "))
def celsius_to_fahrenheit(celsius):
    fahrenheit = (celsius * 9/5) + 32
    return fahrenheit
print(f"Temperature in Fahrenheit: {celsius_to_fahrenheit(celsius)}")
print()
print("Task-8")
length = float(input("Enter length: "))
width = float(input("Enter width: "))
def calculate_area(length, width):
    area = length * width
    return area
print(f"The area of the rectangle is: {calculate_area(length, width)}")
print()
print("The end")
