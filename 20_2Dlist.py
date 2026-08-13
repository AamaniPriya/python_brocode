fruits=    ["mango","apple","orange","coconut"]
vegetables=["potato","brinjal","tomato"]
meats=     ["chicken","fish","turkey"]
groceries=[fruits,vegetables,meats]
for x in groceries:  
    print(x)
    """['mango', 'apple', 'orange', 'coconut']
       ['potato', 'brinjal', 'tomato']
       ['chicken', 'fish', 'turkey']
    """
for x in groceries:
    for y in x:
        print(y,end=" ")
    print()
    """mango apple orange coconut 
       potato brinjal tomato 
       chicken fish turkey """
    
#print(groceries)
#print(groceries[1])  #['potato', 'brinjal', 'tomato']
#print(groceries[1][2])  tomato