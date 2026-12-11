print("Welcome to the Online Shopping Discount System!")
amount = float(input("Enter your purchase amount to see final payable amount: "))
if amount > 0:
    if amount < 1000:
        final_amount = amount + 100
        print(f"No discount applicable below 1000tk purchase.\nYour final payable amount including 100tk delivery charge is: {final_amount:.2f}")
    elif amount < 5000:
        discount = amount * 0.05
        final_amount = amount - discount
        if final_amount < 3000:
            final_amount += 100
            print(f"Your final payable amount after 5% discount is(100tk delivery charge included): {final_amount:.2f}.")
        else:
            print(f"Your final payable amount after 5% discount is: {final_amount:.2f}.")
    elif amount < 10000:
        discount = amount * 0.10
        final_amount = amount - discount
        print(f"Your final payable amount after 10% discount is: {final_amount:.2f}.")
    elif amount >= 10000:
        discount = amount * 0.15
        final_amount = amount - discount
        print(f"Your final payable amount after 15% discount is: {final_amount:.2f}.")
else:
    print("Invalid input. Please enter a positive purchase amount.")