#Exercise 1
n= int(input("Write a Number"))
def print_numbers(n):
   for nums in range(1, n+1):
    print(nums)
print_numbers(n)

#Exercise 2 
numbers=[1,2,3,4,5,6,7,8,9,4,5,96,8,5,5,8,2,2,85,4,5,58,96,3,54,4,1,55,2,32,54]
def even_count(numbers):
  count= 0
  for num in numbers:
    if num % 2 == 0:
     count+= 1
  return count
count_even= even_count(numbers)
print(count_even)

#Exercise 3 
a = 100
b = 100
def find_max(a,b):
  if a > b:
    return a
  elif b > a:
    return b 
  else:
    return a

bigger_num = find_max(a,b)
print(bigger_num)

#Exercise 4 
while True:
  def say_hello(name):
    print("Hello", name)

  def add_two_nums(x,y):
   return x + y

  print("Menu\n " \
  "1. Say Hello \n " \
  "2. Add Two Numbers\n " \
  "3. Exit")

  Choice = input(" What Would you like to Do ?")
  if Choice == "1":
   name= input(" What's Your Name? ")
   say_hello(name)
  elif Choice == "2":
   x= int(input("Write the First Number "))
   y= int(input("Write the Second Number "))
   r= add_two_nums(x,y)
   print(r)
  elif Choice== "3":
   break