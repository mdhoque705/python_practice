#Exercise 1
numbers =[5, 10, 15, 20, 3]
count = 0 
total= 0

for number in numbers:
    if number > 10:
        count+= 1
print(count)

#Exercise 2
for number in numbers:
    if number % 2 == 0:
        total+=number
print(total)

#Exercise 3 
students = [
    {"name":"A","age":17},
    {"name":"B", "age":22},
    {"name":"C", "age":25}
]
count=0
for student in students:
    if student["age"]>18:
        count+=1
        
print(count)

#Exercise 4
products= [
    {"name":"Phone", "price":500},
    {"name":"Laptop", "price":1200}
]
for product in products:
    if product["name"] == "Laptop":
        print(product)
        break

#Challenge
employees= [
    {"name": "A", "salary": 3000},
    {"name": "B", "salary":7000},
    {"name": "C", "salary":8000}
]
count=0
total=0
for employee in employees:
    if employee["salary"]>5000:
        count+= 1
        total+= employee["salary"]
print(count)
print(total)
        