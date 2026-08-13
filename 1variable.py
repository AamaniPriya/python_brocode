print("Hello, World!")
#variable: A container that stores data values(int,float,string,boolean)

#String: A sequence of characters enclosed in quotes
name="Aamani"
print("My name is", name) 
#f-string: A string that allows you to embed expressions inside string literals, using curly braces {}
print(f"My name is {name}") 

#Integer: A whole number without a decimal point
age=20
print("I am", age, "years old")
no_of_siblings=2
print(f"I have {no_of_siblings} siblings")

#Float: A number that has a decimal point
price=19.99
print("The price of the item is", price) 

#Boolean: A data type that can have one of two values: True or False
is_student=True
print(f"I am a student: {is_student}")
is_online=True
if is_online:
    print("I am online")
else:
    print("I am offline")