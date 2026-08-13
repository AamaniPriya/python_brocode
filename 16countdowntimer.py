import time  #Imports the time module, which contains functions related to time.
my_time=int(input("Enter the time in seconds: "))
for x in range (my_time,-1,-1): #countdown backward
    seconds=x % 60
    minutes= int(x/60) % 60
    hours=int(x/3600)
    print(f"{hours:02}:{minutes:02}:{seconds:02}")
    time.sleep(1)   #function  pause the program for 1 second
print("TIMES UP!")  #Prints the message after the 1-second pause.
