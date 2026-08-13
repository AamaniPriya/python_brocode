operator=input("Enter an operator (+ - * /): ")
a=float(input("Enter 1st number: "))
b=float(input("Enter 2nd number: "))
if operator == "+":
    result = a+b
    print(f"The result of {a} + {b} is: {round(result, 2)}")
elif operator == "-" :
    result=a-b
    print(f"The result of {a} - {b} is: {round(result, 2)}")
elif operator == "*" :
    result=a*b
    print(f"The result of {a} * {b} is: {round(result, 2)}")  
elif operator == "/" :
    result=a/b
    print(f"The result of {a} / {b} is: {round(result, 2)}")
else:
    print("Invalid operator. Please enter a valid operator (+, -, *, /).")
    
