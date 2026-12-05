print("Day 2 Session")

name= input("What's your Name ?")
Age= int(input("How Old are you ?"))

def greet(username):
    print("Good Morning!", username)

greet(name)

if Age>=18:
    print("You're an Adult")
else:
    print("You're still a minor")