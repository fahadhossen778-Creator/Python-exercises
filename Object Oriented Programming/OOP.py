print("Task-1(Student Information System)")
class Student:
    def __init__(self, student_name, student_id, department, cgpa):
        self.student_name = student_name
        self.student_id = student_id
        self.department = department
        self.cgpa = cgpa
    def display(self):
        print(f"My name is {self.student_name}")
        print(f"My id is {self.student_id}")
        print(f"My department is {self.department}")
        print(f"My cgpa is {self.cgpa}")
s1 = Student("Fahad", "#001", "Data Science", 3.56)
s2 = Student("Siam", "#002", "Python Programming", 3.78)
s3 = Student("Hamid", "#003", "Graphics Design", 3.90)
s1.display()
print()
s2.display()
print()
s3.display()
print()
print("Task-2(Bank Account)")
class BankAccount:
    def __init__(self, account_holder, account_number, balance):
        self.account_holder = account_holder
        self.account_number = account_number
        self.balance = balance
    def check_balance(self):
        print(f"Account Holder: {self.account_holder}")
        print(f"Account Number: {self.account_number}")
        print(f"Balance: ${self.balance}")
    def deposit(self, amount):
        if amount <= 0:
            print("Deposit amount must be positive")
        else:
            self.balance += amount
            print(f"Deposited: ${amount}. New Balance: ${self.balance}")
    def withdraw(self, amount):
        if amount <= 0:
            print("Withdrawal amount must be positive")
        elif self.balance < amount:
            print("Insufficient balance")
        else:
            self.balance -= amount
            print(f"Withdrawn: ${amount}. New Balance: ${self.balance}")
b1 = BankAccount("Babu", "0015", 3250)
b1.check_balance()
print()
b1.deposit(750)
print()
b1.withdraw(500)
print()
print("Task-3(Rectangle Calculator)")
class Rectangle:
    def __init__(self, length, width):
        self.length = length
        self.width = width
    def calculate_area(self):
        area = self.length * self.width
        return area
    def calculate_perimeter(self):
        perimeter = 2 * (self.length + self.width)
        return perimeter
    def display_details(self):
        print(f"Length: {self.length}")
        print(f"Width: {self.width}")
        print(f"Area: {self.calculate_area()}")
        print(f"Perimeter: {self.calculate_perimeter()}")
R1 = Rectangle(4, 3)
R2 = Rectangle(6, 8)
R3 = Rectangle(12, 9)
R1.display_details()
print()
R2.display_details()
print()
R3.display_details()
print()
print("Task-4(Employee Management)")
class Employee:
    def __init__(self, employee_name, employee_id, salary, designation):
        self.employee_name = employee_name
        self.employee_id = employee_id
        self.salary = salary
        self.designation = designation
    def Salary(self, percentage):
        annual_salary = self.salary * 12
        print(f"Annual Salary: ${annual_salary}")
        increment_amount = self.salary * (percentage / 100)
        self.salary += increment_amount
        print(f"Salary increased by {percentage}%. New Salary: ${self.salary}")
    def employee_details(self):
        print(f"Employee Name: {self.employee_name}")
        print(f"Employee ID: {self.employee_id}")
        print(f"Salary: ${self.salary}")
        print(f"Designation: {self.designation}")
E1 = Employee("Rahat", "#005", 60000, "Software Engineer")
E1.employee_details()
print()
E1.Salary(10)
print()
E1.employee_details()
print()
print("Task-5(Digital Wallet)")
class Wallet:
    def __init__(self, balance):
        self.__balance = balance
    def add_money(self, amount):
        if amount<=0:
            print("Add amount must be greater than 0")
        else:
            self.__balance += amount
            print(f"Added: ${amount}. New Balance: ${self.__balance}")
    def spend_money(self, amount):
        if amount<=0:
            print("Spend amount must be greater than 0")
        elif self.__balance < amount:
            print("Insufficient balance")
        else:
            self.__balance -= amount
            print(f"Spent: ${amount}. New Balance: ${self.__balance}")
    def check_balance(self):
        print(f"Current Balance: ${self.__balance}")
W1 = Wallet(1000)
W1.check_balance()
print()
W1.add_money(500)
print()
W1.spend_money(300)
print()
W1.check_balance()
print()
print("Task-6(Vehicle Inheritance)")
class Vehicle:
    def __init__(self, brand, model, year):
        self.brand = brand
        self.model = model
        self.year = year
    def display_info(self):
        print(f"Brand: {self.brand}")
        print(f"Model: {self.model}")
        print(f"Year: {self.year}")
    def start_engine(self, engine_type):
        self.engine_type = engine_type
        print(f"{self.brand} {self.model} starts with a {self.engine_type} engine.")
class Car(Vehicle):
    def __init__(self, brand, model, year, fuel_type):
        super().__init__(brand, model, year)
        self.fuel_type = fuel_type
    def display_car(self):
        print(f"Brand: {self.brand}")
        print(f"Model: {self.model}")
        print(f"Year: {self.year}")
        print(f"fuel type: {self.fuel_type}")
class Bike(Vehicle):
    def __init__(self, brand, model, year, brakes):
        super().__init__(brand, model, year)
        self.brakes = brakes
    def display_bike(self):
        print(f"Brand: {self.brand}")
        print(f"Model: {self.model}")
        print(f"Year: {self.year}")
        print(f"brakes: {self.brakes}")
class Truck(Vehicle):
    def __init__(self, brand, model, year, Wheels):
        super().__init__(brand, model, year)
        self.Wheels = Wheels
    def display_truck(self):
        print(f"Brand: {self.brand}")
        print(f"Model: {self.model}")
        print(f"Year: {self.year}")
        print(f"Number of wheels: {self.Wheels}")
c = Car("Toyota", "Camry", 2022, "Petrol")
b = Bike("Suzuki", "GSX-R1000", 2021, "Disc Brakes")
t = Truck("Volvo", "VN760", 2020, 6)
c.display_car()
print()
b.display_bike()
print()
t.display_truck()
print()
print("Task-7(University Management)")
class Person:
    def __init__(self, name, age, address):
        self.name = name
        self.age = age
        self.address = address
class Student(Person):
    def __init__(self, name, age, address, student_id, department):
        super().__init__(name, age, address)
        self.student_id = student_id
        self.department = department
    def student_info(self):
        print(f"Student Information:")
        print(f"Name: {self.name}")
        print(f"Age: {self.age}")
        print(f"Address: {self.address}")
        print(f"Student ID: {self.student_id}")
        print(f"Department: {self.department}")
class Teacher(Person):
    def __init__(self, name, age, address, employee_id, subject, salary):
        super().__init__(name, age, address)
        self.employee_id = employee_id
        self.subject = subject
        self.salary = salary
    def teacher_info(self):
        print(f"Teacher Information:")
        print(f"Name: {self.name}")
        print(f"Age: {self.age}")
        print(f"Address: {self.address}")
        print(f"Employee ID: {self.employee_id}")
        print(f"Subject: {self.subject}")
        print(f"Salary: ${self.salary}")
s = Student("Alice", 20, "Faridpur", "S001", "Science")
t = Teacher("Bob", 35, "Barishal", "T001", "Math", 50000)
s.student_info()
print()
t.teacher_info()
print()

print("Task-8(Library Management)")
class Book:
    def __init__(self):
        self.books = {
            "Dopamine detox": {"author": "Thibaut Meurisse", "ISBN": "9788525995179", "availability": True},
            "Think like a monk": {"author": "Jay Shetty", "ISBN": "9781982134488", "availability": True},
            "Animal farm": {"author": "George Orwell", "ISBN": "9780452284241", "availability": True},
            "Rich dad poor dad": {"author": "Robert T. Kiyosaki", "ISBN": "9781612680699", "availability": True}
        }
    def borrow_book(self, title):
        if title in self.books:
            if self.books[title]["availability"]:
                self.books[title]["availability"] = False
                print(f"You've borrowed '{title}'. Enjoy reading!")
            else:
                print(f"Sorry, '{title}' is already borrowed.")
        else:
            print(f"'{title}' does not exist in the library.")
    def return_book(self, title):
        if title in self.books:
            if self.books[title]["availability"] == False:
                self.books[title]["availability"] == True
                print(f"You have returned {title}. Thank you.")
            else:
                print(f"{title} is already available.")
        else:
            print(f"'{title}' does not exist in the library.")
    def book_info(self, title):
        if title in self.books:
            books = self.books[title]
            print(f"Book Information for '{title}':")
        print(f"Author: {books["author"]}")
        print(f"ISBN: {books["ISBN"]}")
        print(f"Availability: {'Available' if books["availability"] else 'Not Available'}")
b = Book()
b.book_info("Rich dad poor dad")
print()
b.borrow_book("Rich dad poor dad")
print()
b.book_info("Rich dad poor dad")
print()
b.return_book("Rich dad poor dad")
print()
b.borrow_book("Animal farm")
print()
b.book_info("Animal farm")
print()
b.borrow_book("Rich dad poor dad")
print()
b.book_info("Rich dad poor dad")
print()
b.borrow_book("Rich dad poor dad")
b.return_book("Rich dad poor dad")
