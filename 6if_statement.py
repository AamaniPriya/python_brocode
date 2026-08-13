#age=int(input("How old are you ? "))
#if age>=18:
    #print("You are eligible to vote.")
#elif age<0:
    #print("Invalid age. Please enter a valid age.")
#else:
    #print("You are not eligible to vote.")
    
    
#response= input("Do you want to continue? (yes/no): ")
#if response=="yes":
    #print("You chose to continue.")
#else:
    #print("You chose not to continue.")
 
 
#name=input("Enter your name: ")
#if name=="":
    #print("You did not enter a name.")
#else:
    #print(f"Hello, {name}!")   


"""    
#Weight converter program
weight=float(input("Enter your weight: "))
unit=input("Enter the unit(kilograms/pounds) (K or L): ")
if unit=="K":
    weight=weight*2.205
    print(f"Your weight in pounds is: {round(weight,2)} lbs")
elif unit=="L":
    weight=weight/2.205
    print(f"Your weight in kilograms is: {round(weight,2)} kg")
else:
    print("Invalid unit. Please enter a valid unit (K or L).")
"""
 
 #temperature convertion program
temperature=float(input("Enter the temperature: "))
unit=input("Enter the unit (celsius/fahrenheit) (C or F): ")
if unit=="C":
    temperature=temperature*9/5+32
    print(f"The temperature in Fahrenheit is: {round(temperature,2)} °F")  
elif unit=="F":
    temperature=(temperature-32)*5/9
    print(f"The temperature in Celsius is: {round(temperature,2)} °C")    
else:
    print("Invalid unit. Please enter a valid unit (C or F).")    