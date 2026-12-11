print("Employee Attendance Analyzer")
employee_name = input("Enter employee name: ")
total_attendance = 0
total_absent = 0
for day in range(1, 31):
    attendance = input(f"Enter attendance for day {day} ('P' for present, 'A' for absent): ")
    if attendance.upper() == 'P':
        total_attendance += 1
    elif attendance.upper() == 'A':
        total_absent += 1
    else:
        print("Invalid input. Please enter 'P' for present or 'A' for absent.")
print(f"Attendance summary for {employee_name}:")
print(f"Total days present: {total_attendance}")
print(f"Total days absent: {total_absent}")
bonus = (total_attendance / 30) * 100
if bonus >= 90:
    print(f"Congratulations {employee_name}! You have earned a bonus for excellent attendance.")
else:
    print(f"{employee_name}, you did not qualify for a bonus this month. Keep up the good work!")