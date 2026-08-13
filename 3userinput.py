 #input()= A function that prompts the user to enter data
           #Returns the entered data as a string data type.

name=input("what is your name ? ")
age=int(input("How old are you ? ")) 

age=age+1

print(f"My name is {name}")
print(f"I am {age} years old")


#Exercise1:Rectangleareacalculator
length=float(input("Enter the length of the rectangle: "))
width=float(input("Enter the width of the rectangle: "))
area=length*width
print(f"The area of the rectangle is: {area} cm^2")


#Exercise2:Shoppingcartprogram.py
item=input("Enter the item you want to buy: ")
price=float(input("What is the price of the item? "))
quantity=int(input("How many items do you want to buy? "))
total=price*quantity
print(f"You have added {quantity} {item}(s) to your cart.")
print(f"The total cost is: ${total}")  
        
        
