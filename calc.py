print("Welcome to my Calculator")
x= int(input("Enter a Number: "))
y= int(input("Enter a Number: "))

def add(x,y):
    r= x + y
    print (r)

def sub(x,y):
    r= x - y
    print(r)

def mul(x,y):
    r= x * y
    print(r)

def div(x,y):
    r= x / y
    print(r)

Choose= input("What Operation do you want to perform ?\n" 
"1. Add\n"
"2. Subtract\n" 
"3. Multiply\n" 
"4. Division\n")

if Choose == "1":
    add(x,y)
elif Choose == "2":
    sub(x,y)
elif Choose == "3":
    mul(x,y)
elif Choose == "4":
    div(x,y)
else:
    print("Invalid Input")