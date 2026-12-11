print("Electricity Bill Calculator")
c_name = input("Enter your name: ")
units = float(input("Enter the number of units consumed: "))
if units > 0:
    if units <= 100 :
        bill = units * 5
        bill += 100
    elif units <= 200:
        bill = (100 * 5) + (units - 100) * 7
        bill+= 100
    elif units <= 300:
        bill = (100 * 5) + (100 * 7) + (units - 200) * 8
        bill += 100
    elif units > 300:
        bill = (100 * 5) + (100 * 7) + (100 * 8) + (units - 300) * 10
        bill += 100
else:
    print("Invalid input. Please enter a positive number of units.")
print(f"Hello {c_name}!\nYour total consumed units: {units}.\nYour total electricity bill including fixed charges: {bill}.")
