#name=input("enter your full name: ")
#result=len(name)  #character includes spaces too #find length
#result=name.find("i")  #finds the index of the first occurrence of the character
#result=name.rfind("i")  #finds the index of the last occurrence of the character
#returns -1 if character is not found
#result=name.capitalize()  #capitalizes the first letter of the string
#result=name.upper()  #converts the string to uppercase
#result=name.lower()  #converts the string to lowercase
#result=name.isdigit()  #checks if the string contains only digits
#result=name.isalpha()  #checks if the string contains only alphabetic characters
#result=name.count("s") #counts the number of occurrences of the character
#result=name.replace("a","@")  #replaces all occurrences of the character with another character

#print(result)   


#print(help(str)) #all of the string method available in python


"""
#validate user input exercise
1)username is no more than 12 character
2)username must not contain spaces
3)username must not contain digits
"""

username=input("Enter your username: ")
if len(username)>12:
    print("Username must be no more than 12 characters.")
elif username.find(" ")!=-1:
    print("Username must not contain spaces.")
elif not username.isalpha():
    print("Username must not contain digits.")
else:
    print(f"Welcome, {username}!") 

