# +,-,*,/,%,//,** are arithmetic operators

#friends=5
#friends=friends ** 2  #square of friends


#Mathematical functions in python

#x=3.14
#y=-3
#z=2
#result=round(x)     3
#result=abs(y)       3
#result=pow(z,2)     4
#result= max(x,y,z)    3.14
#result= min(x,y,z)   
#print(result)

#import math
#x=9
#print(math.pi)
#print(math.e)
#result=math.sqrt(x)  #square root of x
#result=math.ceil(3.14)  #rounds up to the nearest integer     4
#result=math.floor(3.14)  #rounds down to the nearest integer   3
#print(result)

#Circumference of a circle=2πr
#import math 
#radius=float(input("Enter the radius of the circle: "))
#circumference=2*math.pi*radius
#print(f"The circumference of the circle is: {round(circumference ,2)} cm")
 
#Area of a circle=πr^2
#import math
#radius=float(input("Enter the radius of the circle: "))
#area=math.pi*pow(radius,2)
#print(F"area of the circle is: {round(area,2)} cm^2")

#Hypotenuse of a right triangle=√(a^2+b^2)
import math
a=float(input("Enter the length of side a: "))
b=float(input("Enter length of side b: "))
c=math.sqrt(math.pow(a,2)+math.pow(b,2))
print(f"The length of the hypotenuse is: {round(c,2)}")