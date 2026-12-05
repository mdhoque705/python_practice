#Exercise 1
def show_name(name):
    return(name)

name= show_name("MD Mubassirul Hoque")
print(name)

#Exercise 2 
def greeting(name):
    return "Hello",name

say_hello= greeting("MD Mubassirul Hoque")
print (say_hello)

#Exercise 3 
def Addition(x,y):
    r = x + y
    return(r)

Total= Addition(2,3)
print(Total)

#Exercise 4 
numbers=[]
def count_even_nums(numbers):
    count=0
    for num in numbers:
        if num % 2 ==0:
            count += 1
    return(count)

results= count_even_nums([1,2,3,4,5,6])
print(results)

#Exercise 5
students= [
      {"name":"A", "Age":17},
      {"name":"B", "Age":22}
  ]
def Student_count(students):
  count= 0
  for student in students:
      if student["Age"]> 18:
          count+=1
  return(count)

Adult_Students=Student_count(students)
print(Adult_Students)

#Challenge
products= ["Apple","Banana"]
def find_product(name):
    for product in products:
        if name == product:
            return product, "was Found!"

lookup_results= find_product("Apple")
print(lookup_results)
    