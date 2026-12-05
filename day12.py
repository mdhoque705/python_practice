##Exercise 1 
count = 0
while count <= 9:
    count +=1
    print(count)

##Exercise 2 
while True: 
    put_numbers= input("Write A Number: ")
    if put_numbers == "stop":
        break

##Exercise 3 
count_even= 0
finished="Press Y to end"
print("If the program asks for another number after entering a number then the Number is odd and Number of Even Numbers stays the same")
while True:
    nums= int(input("Write a Number: "))
    
    if nums % 2 ==0:
        count_even+=1
        print(f"Count of even numbers:", count_even)
        finished= input("Press Y to End or Press enter for the next Number: ")
    if finished == "Y":
        break

##Exercise 4
while True:
    print("1. Say Hello")
    print("2. Add Numbers")
    print("3. Exit")
    
    choice=int(input("Enter the number of your Choice: "))
    if choice == 1:
     print("Hello")
    elif choice == 2:
     num_1=int(input("Enter a number: "))
     num_2= int(input("Enter a Number: "))
     results= num_1 + num_2
     print(f"Results:", results)
    elif choice == 3:
     break