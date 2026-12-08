print("Task-9")
n = int(input("Enter a number: "))
def factorial(n):
    if n == 0 or n == 1:
        return 1
    for i in range(n-1, 1, -1):
        n *= i
    return n
print(f"The factorial of {n} is: {factorial(n)}")
print()
print("Task-10")
n = int(input("Enter multiplier: "))
def multiplication_table(n):
    for i in range(1, 11):
        print(f"{n} x {i} = {n * i}")
multiplication_table(n)
print()
print("Task-11")
number = int(input("Enter a number to check if it's prime: "))
def is_prime(number):
    if number < 2:
        print(f"{number} is not a prime number.")
        return False
    prime = True
    for n in range(2, number):
        if number % n == 0:
            prime = False
            break
    if prime:
        print(f"{number} is a prime number.")
    else:
        print(f"{number} is not a prime number.")
    return prime
print(is_prime(number))
print()
print("Task-12")
text = input("Enter a text to count the number of vowels: ")
def count_vowels(text):
    vowels = "aeiouAEIOU"
    count = 0
    for char in text:
        if char in vowels:
            count += 1
    return count
print(f"The number of vowels in the text is: {count_vowels(text)}")
print()
print("Task-13")
number1 = int(input("Enter a number to see the sum of its digits: "))
def sum_of_digits(number1):
    total = 0
    while number1 > 0:
        total += number1 % 10
        number1 //= 10
    return total
print(f"The sum of the digits of the number is: {sum_of_digits(number1)}")
print()
print("Task-14")
pal_text = input("Enter a text to check if it's a palindrome: ")
def is_palindrome(pal_text):
    pal_text = pal_text.lower()
    if pal_text == pal_text[::-1]:
        print(f"{pal_text} is a palindrome.")
    else:
        print(f"{pal_text} is not a palindrome.")
is_palindrome(pal_text)
print()
print("Task-15")
start = int(input("Enter the starting point : "))
end = int(input("Enter the ending point : "))
def print_even_numbers(start, end):
    print(f"Even numbers between {start} and {end} are: ")
    if start and end >= 0:
        for num in range(start, end + 1):
            if num % 2 == 0:
                print(num, end=" ")
print_even_numbers(start, end)
print()
print("Task-16")
numbers = list(map(int, input("Enter a list of numbers separated by spaces: ").split())) #How this works?
def calculate_sum(numbers):
    total = 0
    for num in numbers:
        total += num
    return total
print(f"The sum of the numbers in the list is: {calculate_sum(numbers)}")