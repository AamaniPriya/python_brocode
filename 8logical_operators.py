"""
    logical operators= evaluate multiple conditions (or,and,not)
    or= atleast one condition must be True
    and= both conditions must be True
    not= inverts the condition (not False, not True)
    
"""

"""
temp=36
is_raining = False
if temp >35 or temp<0 or is_raining:
    print("The outdoor event is cancelled")
else:
    print("The outdoor event is on")   
"""

temp=3
is_sunny=True
if temp>=28 and is_sunny:
    print("It is hot outside!")
elif 20<temp<28 and is_sunny:
    print("It is warm outside!")  
elif 20<temp<28 and not is_sunny:
    print("It is cloudy outside!") 
elif temp<0 and not is_sunny:
    print("It is snowing outside!") 
else:
    print("It is cold outside!")