print("Restaurant Order Management System")
def Order():
    print("""Menu:
    1.Burger---250Tk
    2.Pizza---500Tk
    3.Pasta---300Tk
    4.Coffee---120Tk
    5.Sandwich---180Tk
    6.Type 'exit' to exit menu""")
    menu = {"Burger":250, "Pizza":500, "Pasta":300, "Coffee":120, "Sandwich":180}
    sub_total = 0
    while True:
        item = input("Enter the item name from the menu: ")
        item1 = item.title()
        quantity = int(input("Enter Quantity: "))
        if item1 in menu.keys():
            sub_total += (menu[item1] * quantity)
        elif item1 == "Exit":
            break
        else:
            print("Invalid input! Enter a name from the menu.")
    if sub_total >= 1000:
        discount = sub_total - (sub_total * 0.1)
        grand_total = discount + (discount * 0.05)
        print(f"Your net bill after 10% discount and 5% vat: {grand_total}Tk only")
    else:
        print(f"Your net bill is: {sub_total}Tk only")
Order()