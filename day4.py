print("Welcome to Day 4 !")

name= input("Enter Your Name: ")
times= int(input("How many do you want to be greeted ? "))
for i in range(times):
    print("Hello", name)

for i in range(times):
    print(i+1,"-","Hello",name)