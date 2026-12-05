## Exercise 1 
def find_total(numbers):
    total = 0
    for num in numbers:
        total += num
    return total

list_a= [1,2,3,4,5,6,7,8,9,10,-1]
listTotal= find_total(list_a)
print(listTotal)

## Exercise 2 
def find_biggest(numbers):
    biggest_num= 0
    for num in numbers:
        if num > biggest_num:
            biggest_num = num
    return biggest_num
    
biggest_number= find_biggest(list_a)
print(biggest_number)

## Exercise 3 
def find_smallest(numbers):
    smallest = 0 
    for num in numbers:
        if num < smallest:
            smallest = num
    return smallest

smallest_number= find_smallest(list_a)
print(smallest_number)

## Exercise 4

names=  ["Ali", "John", "Sara"]
target= input("Write the Name You are looking for")
def search_name(names,target):
    for name in names:
        if name == target:
         return True
    return False

name_lookup= search_name(names,target)
print(name_lookup)

## Exercise 5 
marks = [40, 80, 90]
def find_average(marks):
    avg= find_total(marks)/len(marks)
    return avg

average_marks= find_average(marks)
print(average_marks)

## Mini Challenge
students=[
    {"name":"Ali", "Age":29},
    {"name":"Kashem", "Age":39},
    {"name":"Jalil", "Age":58}] 
while True:  
 print("Menu\n" \
 "1. Add Students\n" \
 "2. View Students\n" \
 "3. Search Student\n" \
 "4. Exit")
 choice= input("Choose an option from the Menu")

 

 def add_students(students):
    add_name = input("Write the name")
    add_age = input("Write the Age of the Student")
    new_student = {
        "name": add_name,
        "Age": add_age
    }

    students.append(new_student)

 def view_students(students):
    return students

 def search_students(students):
    for student in students:
        if target_stud == student["name"]:
            return True
    return False 


 
 if choice == "1":
    add_students(students)


 if choice == "2":
    print(view_students(students))

 if choice =="3":
    target_stud= input("Write the Name of the student you are looking for ? ")
    results= search_students(students)
    print(results)

 if choice == "4":
    break