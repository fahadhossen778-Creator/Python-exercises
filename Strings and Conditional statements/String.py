print("1.")
sentence = input("Write a sentence: ")
print("The length of your sentence is:",len(sentence),"characters")
print("The first character of your sentence is:",sentence[0])
print("The last character of your sentence is:",sentence[-1])
print("There are",sentence.count(" "),"spaces in your sentence")
print()

print("2.")
print("Uppercase form of your sentence:",sentence.upper())
print("Lowercase form of your sentence:",sentence.lower())
print("Titlecase form of your sentence:",sentence.title())
print("Capitalize form of your sentence:",sentence.capitalize())
print()

print("3.")
print("Your sentence in reverse:",sentence[::-1]) #I have tried my best to do it by myself, but I took help from AI
print()

print("4.")
word = input("Enter a word to check if it's palindrome: ")#I have tried my best to do it by myself, but I took help from AI
if word.lower() == word[::-1].lower():
    print("The word is palindrome")
else :
    print("The word is'nt palindrome")
print()

print("5.")
replace_word = input("Enter a sentence containing \"python\":")
print("The result of replacing is:\t",replace_word.replace("python","programming"))
print()

print("6.")
user_name = input("Enter your full name: ")
user_name2 = user_name.lower()
print("Your username is:",user_name2.replace(" ","_"))
print()

print("7.")
string = input("Enter any sentence:")
string2 = string.lower()
Char = input("Enter a single character:")
Char2 = Char.lower()
print("There are",string2.count(Char2),Char2,"'s in your sentence")
print()
print("The End")
