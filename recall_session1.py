##Challenge 1
i = 0 
for i in range(5):
    print (i)

a = 0
while a <= 5:
    a += 1
    print(a)

sleep_time= input("When Will You Sleep ? Put the time in 24 hours Format")
if sleep_time == "23":
    print("That's A Great time to Sleep")
elif sleep_time == "22":
    print("one of the best times to sleep")
else:
    print("Fix your Sleep Schedule")

## Challenge 2
while True:
 print("Menu:\n 1. Say Hello\n 2. Add Two Numbers \n 3.Exit")
 user_input= input("What Do you want to Do ?")
 if user_input == "1":
     print("Hello")
 elif user_input =="2":
     x= int(input("write a Number "))
     y= int(input("Write A Number: "))
     result= x + y
     print(result)
 elif user_input == "3":
     break 
 
#Challenge 3 
numbers=[1,2,3,4,5,6,7,8,9,10,11,12,13,14]
count = 0
for num in numbers:
    if num % 2 == 0:
        count += 1
print(count)