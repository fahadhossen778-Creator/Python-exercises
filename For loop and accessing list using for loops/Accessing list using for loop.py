print("Task-13")
numbers = [12, 45, 7, 89, 34, 67 ,23]
max_num = numbers[0]
for n in numbers:
    if n > max_num:
        max_num = n
print(f"The maximum number in the list is: {max_num}")
print()
print("Task-14")
Numbers = [10, -5 , 0, 25, -12, 0, -3, 15]
neg = 0
pos = 0
zero = 0
for n in Numbers:
    if n < 0:
        neg += 1
    elif n > 0:
        pos += 1
    else:
        zero += 1
print(f"Negative numbers = {neg}")
print(f"Positive numbers = {pos}")
print(f"Zeroes = {zero}")
print()
print("Task-15")
numberS = [10, 20, 30, 40, 50]
total = 0
for n in numberS:
    total += n
print(f"The average of the list = {total / len(numberS)}")
print()
print("Task-16")
strinG = input("Write a word or sentence: ")
char = input("Enter a character to count: ")
count = 0
for i in strinG:
    if i == char.lower() or i == char.upper():
        count += 1
print(f"The character '{char}' appears {count} times in the string.")
print()
print("Task-17")
prime = int(input("Enter a number to check if it's prime: "))
if prime > 1:
    for i in range(2, int(prime**0.5) + 1): # Took help from AI
        if prime % i == 0:
            print(f"{prime} is not a prime number.")
            break
    else:
        print(f"{prime} is a prime number.")
else:
    print("Invalid input! Please enter a number greater than 1.")
print()
print("Task-18")
for i in range(2, 101):
    is_prime = True
    for j in range(2, int(i**0.5) + 1): # Took help from AI
        if i % j == 0:
            is_prime = False
            break
    if is_prime:
        print(i, end=" ")
print()
print("Task-19")
num = int(input("Enter the term of fibonacci sequence: "))
a, b = 0, 1
for i in range(num):
    print(a, end=" ") # Took help from AI
    a, b = b, a + b
print()
print("Task-20")
list1 = [10, 20, 30, 40, 50]
list2 = [30, 40, 50, 60, 70]
list3 = []
for i  in list1:
    if i in list2:
        list3.append(i)
print(f"The common elements in both lists are: {list3}")
print()
print("Task-21")
n = int(input("Enter a number : "))
for i in range(n):
    for j in range(i + 1):
        print("*", end="")
    print()
print()
print("Task-22")
for i in range(1, 10):
    for j in range(1, i + 1):
        print(j, end="")
    print()
print()
print("Task-23")
numbers = [10, 20, 30, 20, 40, 10, 50, 30]
d_num = []
c = 0
for i in numbers:
    c = numbers.count(i)
    if c > 1:
        d_num.append(i)
set_d_num = set(d_num)
print(f"The duplicate numbers in the list are: {list(set_d_num)}")
print()
print("Task-24")
digi = int(input("Enter a number: "))
dig = str(digi)
for i in range(len(dig) + 1):
    t = int(sum(int(d) for d in dig[:i])) # Took help from AI
print(f"The sum of the digits = {t}")