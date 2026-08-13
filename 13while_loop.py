#while loop= executes some code WHILE some condition is true

"""
name=input("Enter your name: ")
while name =="":
    print("You did not enter your name. Please try again.")
    name=input("Enter your name: ")
print(f"Hello {name}!")
"""   
'''
age=int(input("Enter your age: "))
while age<0:
    print("You did not enter a valid age. Please try again.")
    age=int(input("Enter your age: "))
print(f"You are {age} years old.-7")    
'''
'''
food = input("Enter a food you like (q to quit):")
while food!="q":
    print(f"You like {food}")
    food = input("Enter another food you like (q to quit):")
print("bye")
'''

num = int(input("enter a number between 1 to 10: "))
while num<1 or num >10:
    print(f"{num} is invalid") 
    num = int(input("enter a number between 1 to 10: "))
print(f"Your number is {num}")
    
