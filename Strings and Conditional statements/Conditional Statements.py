print("Task-3 and Task-4 is completed in the previous home tasks.")
print("1.")
print("Enter an integer to check if it is positive, negative or zero.")
num = int(input("Enter an integer: "))
if num < 0:
    print("The number is negative.")
elif num > 0:
    print("The number is positive.")
else:
    print("The number is zero.")
print()

print("2.")
print("Enter an integer to check if it is even or odd.")
num2 = int(input("Enter an integer: "))
if num2 % 2 == 0:
    print("The number is even.")
elif num2 % 2 == 1:
    print("The number is odd.")
else:
    print("Invalid input!")
print()

print("3.")
print("Enter your age to check if you can vote or not.")
age = int(input("Enter your age: "))
if age > 18:
    print("You can vote.")
elif age < 18:
    print("You can't vote.")
else:
    print("Invalid input!")
print()

print("4.")
print("Enter three integers to find the largest number.")
a = int(input("Enter an integer 'a': "))
b = int(input("Enter an integer 'b': "))
c = int(input("Enter an integer 'c': "))
if a > b and a > c:
    print("The largest number is",a)
elif b > a and b > c:
    print("The largest number is",b)
else:
    print("The largest number is",c)
print()

print("5.")
print("Enter your marks to check your grade.")
mark = int(input("Enter your marks out of 100: "))
if mark < 0 or mark > 100:
    print("Invalid marks!")
elif mark >= 80 and mark <= 100:
    print("Your grade is \"A+\"")
elif mark >= 70 and mark <= 79:
    print("Your grade is \"A\"")
elif mark >= 60 and mark <= 69:
    print("Your grade is \"A-\"")
elif mark >= 50 and mark <= 59:
    print("Your grade is \"B\"")
elif mark >= 40 and mark <= 49:
    print("Your grade is \"C\"")
else:
    print("Your grade is \"F\"")
print()

print("6.")
print("Enter a year to check if it is a leap year.")
year = int(input("Enter a year to check leap year: "))
if year < 0:
    print("Invalid input!")
elif year % 4 == 0:
    print("It is a leap year.")
elif year % 4 == 1:
    print("It is not a leap year.")
print()

print("7.")
print("Enter two numbers and an operator to perform a calculation.")
n1 = float(input("Enter a number: "))
n2 = float(input("Enter another number: "))
op = input("Enter a operator (+, -, *, /): ")
if op == "+":
    print("Result =",(n1+n2))
elif op == "-":
    print("Result =",(n1-n2))
elif op == "*":
    print("Result =",(n1*n2))
elif op == "/":
    if n2 <= 0:
        print("Can't divide by zero!")
    print("Result =",(n1/n2))
else:
    print("Invalid input!")
print()

print("8.")
print("Enter your credentials to login.")
name = "Fahad"
nam = input("Enter name: ")
password = "fahad778"
p2 = input("Enter password: ")
if (name == nam) and (password == p2):
    print("Login successful")
else:
    print("Invalid credentials!")
print()

print("9.")
print("Enter three sides of a triangle to check if it is possible or not and also find the type of triangle.")
print("Enter the value of triangle sides")
x = int(input("Enter the length of \"x\": "))
y = int(input("Enter the length of \"y\": "))
z = int(input("Enter the length of \"z\": "))
if (x + y < z):
    print("Triangle is not possible!")
elif (x + z < y):
    print("Triangle is not possible!")
elif (y + z < x):
    print("Triangle is not possible!")
elif x == y == z:
    print("The triangle is equilateral")
elif (x == y) or (x == z) or (y == z):
    print("The triangle is isosceles")
else:
    print("The triangle is scalene")
print()

print("10.")
print("Enter your age to check the price of your ticket.")
age2 = int(input("Enter your age: "))
if age2 <= 0:
    print("Invalid input!")
elif age2 < 5:
    print("Your price is free.")
elif age2 >= 5 and age2 <= 12:
    print("Your price is 100TK.")
elif age2 >= 13 and age2 <= 59:
    print("Your price is 200TK.")
elif age2 >= 60:
    print("Your price is 100TK.")
print("Task-3 and Task-4 is completed in the previous home tasks.")
print("The End")