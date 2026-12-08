print("Task-19(Create a Student Dictionary)")
student_info = {"Name":"Rahim",
                "Age":21,
                "Department":"CSE",
                "CGPA":3.75}
print(f"{student_info["Name"]}\n{student_info["Age"]}\n{student_info["Department"]}\n{student_info["CGPA"]}")
print()
print("Task-20(Add, Update, and Delete)")
student = {"name":"Rahim",
                "age":21,
                "department":"CSE"}
student.update({"cgpa":3.75})
print(student)
student["age"] = 22
print(student)
student["department"] = "AI"
print(student)
student.pop("cgpa")
print(student)
print()
print("Task-21(Dictionary Methods)")
student_1 = {"name":"Karim",
             "age":23,
             "department":"EEE"}
print(student_1.keys())
print(student_1.values())
print(student_1.items())
print(student_1.get("cgpa", "Not available"))
print()
print("Task-22(Check Dictionary Keys)")
products = {"keyboard":1200,
            "mouse":800,
            "monitor":15000,
            "cpu":25000,
            "laptop":75000}
if "laptop" in products:
    print(f"The price of laptop is {products["laptop"]}")
else:
    print("product not found")
print()
print("Task-23(Merge Dictionaries)")
dict1 = {"a":10, "b":20}
dict2 = {"c":30, "d":40}
dict3 = dict1|dict2
print(dict3)
dict3.update({"e":50})
print(dict3)
print()
print("Task-24(Nested Dictionary)")
student_2 = {"student1":{"name":"Rahim", "marks":85},
             "student2":{"name":"Karim", "marks":90},
             "student3":{"name":"Sakib", "marks":78}
             }
print(student_2["student1"]["marks"])
print(student_2["student2"]["name"])
print(student_2["student3"]["marks"])
print(student_2["student2"])
print()
print("Task-25(Dictionary from Two Lists)")
keys = ["name", "age", "department"]
values = ["Rahim", 21, "CSE"]
student_3 = dict(zip(keys, values))
print(student_3)
print()
print("Task-26(Update Product Prices)")
pro_price = {"rice":60, "potato":20, "onion":40}
print(pro_price)
pro_price.update({"rice":((pro_price["rice"])+pro_price["rice"] * 0.1)})
pro_price.update({"potato":((pro_price["potato"])+pro_price["potato"] * 0.1)})
pro_price.update({"onion":((pro_price["onion"])+pro_price["onion"] * 0.1)})
print(pro_price)
print()
print("Task-27(Create a Set)")
set1 = {10,20,30,20,40,10,50}
print(set1)
print(len(set1))
print()
print("Task-28(Add and Remove Elements)")
numbers = {10,20,30,40,50}
print(numbers)
numbers.add(60)
print(numbers)
numbers.update({70})
print(numbers)
numbers.remove(30)
print(numbers)
numbers.discard(100)
print(numbers)
print()
print("Task-29(Set Union and Intersection)")
A = {1,2,3,4,5}
B = {4,5,6,7,8}
print(A.union(B))
print(A.intersection(B))
print(A.difference(B))
print(B.difference(A))
print()
print("Task-30(Remove Duplicate Names)")
names = ["Rahim", "Karim", "Rahim", "Sakib", "Karim", "Nila"]
print(names)
names = set(names)
print(names)
names = list(names)
print(names)
print("The end")