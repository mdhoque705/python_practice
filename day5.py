print("Welcome to Day 5")

name = input("Enter Your Name: ")
times= int(input("How many times do you want to be Greeted ? "))

for i in range(times):
    if i % 2 == 0:
        print(i + 1, "- Hello", name)
    else:
        print(i + 1, "- Hi", name)