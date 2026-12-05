print("Welcome to Day 9 !")

#Exercise 1
numbers = [5, 12, 18, 3, 20]
for number in numbers:
    if number > 10:
        print(number)

#Exercise 2
for number in numbers:
    if number % 2 == 0:
        print(number)

#Exercise 3
students= [
    {"name":"Allen","Age":17},
    {"name":"Sean", "Age":22},
    {"name":"Xen", "Age":20}
]

for student in students:
    if student["Age"]>18:
        print(student["name"])

#Exercise 4
products=[
    {"name":"Tomato", "Price":100},
    {"name":"Carrot", "Price": 650},
    {"name":"Chicken", "Price": 1000}
]
for product in products:
    if product["Price"]> 500:
        print(product)

#Exercise 5 
for product in products:
    if product["Price"]> 500:
        print(product["name"], product["Price"])

#Challenge
employees= [
    {"name":"John", "Salary":5000},
    {"name":"Paul", "Salary":1000},
    {"name":"Donny", "Salary": 4350}
]

for employee in employees:
    if employee["Salary"]> 4000:
        print(employee)
     
for employee in employees:
    if employee["Salary"]> 4000:
        print(employee["name"], employee["Salary"])