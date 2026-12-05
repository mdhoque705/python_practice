print("Day 3 Session")

name= input("What's Your Name ?")
age= int(input("Enter Your Age:"))

for i in range(3):
    print("Hello!",name)

if age < 13:
    print("You are still a Child")
elif age < 18:
    print("You are a Teenager")
elif age < 60:
    print("You are an adult")
else:
    print("You are a Senior")