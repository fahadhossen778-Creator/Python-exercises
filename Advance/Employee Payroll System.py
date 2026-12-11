print("Employee Payroll System")
print()
class Employee:
    def __init__(self, employee_ID, employee_name, basic_salary, allowance, deduction):
        self.employee_ID = employee_ID
        self.employee_name = employee_name
        self.basic_salary = basic_salary
        self.allowance = allowance
        self.deduction = deduction
    def gross_salary(self):
        G_salary = self.basic_salary + self.allowance
        return G_salary
    def net_salary(self):
        N_salary = self.gross_salary() - self.deduction
        return N_salary
    def employee_details(self):
        print(f"Employee ID: {self.employee_ID}")
        print(f"Employee Name: {self.employee_name}")
        print(f"Basic Salary: {self.basic_salary}")
        print(f"Allowance: {self.allowance}")
        print(f"Deduction: {self.deduction}")
        print(f"Gross Salary: {self.gross_salary()}")
        print(f"Net Salary: {self.net_salary()}")
emp1 = Employee("001", "Fahad", 35000, 5000, 1000)
emp2 = Employee("002", "Tamim", 30000, 2000, 6000)
emp3 = Employee("003", "Tania", 20000, 8000, 3000)
employees = [emp1, emp2, emp3]
for emp in employees:
    emp.employee_details()
    print()
highest_paid = employees[0]
for emp in employees:
    if emp.net_salary() > highest_paid.net_salary():
        highest_paid = emp
print("Employee Receiving Highest Net Salary")
print(f"Name: {highest_paid.employee_name}")
print(f"Net Salary: {highest_paid.net_salary()}")