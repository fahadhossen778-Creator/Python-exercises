balance = 20000
while True:
    print(f"""\tATM Transaction System
    1. Deposit
    2. Withdraw
    3. Check Balance
    4. Exit""")
    choose = int(input("Enter your choice(1-4): "))
    if choose == 1:
        d_amount = int(input("Enter the amount to deposit: "))
        if d_amount > 0:
            balance += d_amount
            print(f"Your amount has been deposited successfully.\nYour current balance is: {balance}.")
        else:
            print("Invalid input. Please enter a positive amount to deposit.")
    elif choose == 2:
        w_amount = int(input("Enter the amount to withdraw: "))
        if w_amount > 0: 
            if w_amount <= balance:
                balance -= w_amount
                print(f"Your amount has been withdrawn successfully.\nYour current balance is: {balance}.")
            else:
                print("Insufficient balance. Please enter a valid amount to withdraw.")
        else:
            print("Invalid input. Please enter a positive amount to withdraw.")
    elif choose == 3:
        print(f"Your current balance is: {balance}.")
    elif choose == 4:
        print("Thank you for using the ATM Transaction System. Goodbye!")
        break
