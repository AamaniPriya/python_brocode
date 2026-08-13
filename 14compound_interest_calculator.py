principle=float(input("Enter the principle amount: "))
while principle<=0:
    print("principle can't be less than or equal to zero")
    principle=float(input("Enter the principle amount: "))
    
rate=float(input("Enter the interest rate: "))  
while rate<=0:
    print("rate can't be less than or equal to zero")
    rate=float(input("Enter the interest rate: "))
    
time=float(input("Enter the time in years : "))
while time<=0:
    print("time can't be less than or equal to zero")
    time=float(input("Enter the time in years : "))
    
total = principle*pow((1+rate/100),time)
print(f"Balance after {time} year/s: ${total:.2f}")
    
    
    

