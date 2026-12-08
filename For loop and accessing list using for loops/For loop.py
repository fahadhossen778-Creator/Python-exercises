print("Task-1")
for i in range(1, 21):
    print(i, end=" ")
print()
print("Task-2")
for i in range(0, 51, 2):
    print(i, end=" ")
print()
print("Task-3")
for i in range(1, 31, 2):
    print(i, end=" ")
print()
print("Task-4")
a = int(input("Enter a number: "))
for i in range(1, 11):
    print(f"{a} x {i} = {a*i}")
print()
print("Task-5")
sum = 0
for i in range(1, 101):
    sum += i
print(f"The sum of first 100 natural numbers is: {sum}")
print()
print("Task-6")
for i in range(20, 0, -1):
    print(i, end=" ")
print()
print("Task-7")
for i in range(1, 16):
    print(f"The square of {i} = {i**2}")
print()
print("Task-8")
string = input("Write a word or sentence: ")
for i in string:
    print(i)
print()
print("Task-9")
total = 0
for i in range(0, 101, 2):
    total += i
print(f"The sum of even numbers from 0 to 100 is: {total}")
print()
print("Task-10")
num = int(input("Enter a positive integer: "))
fact = 1
for i in range(1, num + 1):
    fact *= i
print(f"The factorial of {num} = {fact}")
print()
print("Task-11")
String = input("Write a word or sentence: ")
v_count = 0
for i in String:
    if i in "aeiouAEIOU":
        v_count += 1
print(f"The number of vowels in the string is: {v_count}")
print()
print("Task-12")
sTring = input("Write a word or sentence: ")
for i in range(len(sTring) -1, -1, -1):
    print(sTring[i], end="")
print()
print("The end")
