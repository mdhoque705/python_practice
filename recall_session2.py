## Exercise 1 
for numbers in range(1,21):
    print(numbers)

number= 0
while number < 20:
    number += 1
    print(number) 

## Exercise 2 
def count_even(numbers):
    count= 0 
    numbers=[1,2,3,4,5,6,7,8,9,10,11,12]
    for num in numbers:
        if num%2 == 0:
            count+=1
    return count

evennum_count= count_even(numbers)
print(evennum_count)

#Exercise 3
a= int(input("Write a Number"))
b= int(input("Write a Number"))
def find_max(a,b):
    if a>b:
        return(a)
    elif b>a:
        return(b)
    else:
        return(a)

bigger_number= find_max(a,b)
print(bigger_number)

#Exercise 4
while True:
  print("Menu \n"
  "1. Say Hello\n" \
  "2. Add Two Numbers\n" \
  "3. Check If a Number is Odd or Even\n" \
  "4. Exit")
  choice= int(input("Write the number of your choice\n"))

  def say_hello(name):
    print("Hello!", name)

  def add_nums(a,b):
    return a + b

  def check_num(num):
    if num % 2 == 0:
        print("The number is even ")
    else:
        print("Odd number")
        
  if choice == 1:
     name= input("What's Your Name ?")
     say_hello(name)
  elif choice == 2:
     a = int(input("Write a Number "))
     b = int(input("Write a Number "))
     result = add_nums(a,b)
     print(result)
  elif choice == 3:
     num = int(input("Write the Number"))
     check_even_odd = check_num(num)
     print(check_even_odd)
  elif choice == 4:
     break

#Exercise 5 
students= [
   {"name":"Md Mubassirul Hoque","age":20},
   {"name":"Maliha Anzum", "age":19},
   {"name":"TanTan", "age":15}
]
for student in students:
   if student["age"]> 18:
      print(student)

#Mini Challenge 
products=["Mango", "Apple", "Banana"]
lookup=input("What Product are you looking for ?")
found = False 
for product in products:
   if lookup == product:
     found = True 

if found:
   print("Found !")
else:
   print("Not Found !")