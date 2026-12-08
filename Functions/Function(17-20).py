print("Task-17")
numbers = [int(x) for x in input("Enter a list of numbers separated by spaces: ").split()]# How this works?
def find_largest(numbers):
    large = 0
    for n in numbers:
        if n > large:
            large = n
    return large
print(f"The largest number in the list is: {find_largest(numbers)}")
print()
print("Task-18")
items = input("Enter a list of items separated by spaces: ").split()
def remove_duplicates(items):
    items2 = items.copy()
    set_items = set(items2)
    list_items = list(set_items)
    return list_items
print(f"List without duplicates = {remove_duplicates(items)}")
print()
print("Task-19")
marks = [int(x) for x in input("Enter a list of marks separated by spaces: ").split()]
def calculate_average(marks):
    average = sum(marks)/len(marks)
    return average
print(f"Average mark = {calculate_average(marks)}")
print()
print("Task-20")
sentence = input("Enter a text to count words: ")
def count_words(sentence):
    count = sentence.count(" ")
    word_count = count + 1
    return word_count
print(f"Number of words in this sentence = {count_words(sentence)}")
print()
