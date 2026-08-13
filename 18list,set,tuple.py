#collection = single "variable" used to store multiple value
# List = [] ordered and changeable. Duplicates OK
# Set = {} unordered and immutable, but add/remove OK , No Duplicates
#Tuple = () ordered and unchangeable. Duplicates OK. FASTER than list
#dictionary

fruit=["apple" ,"orange" , "mango" , "banana"]
#print(fruit[::2])  #indexing
#print(dir(fruit)) #to list different methods that are available to a collection
#print(help(fruit))  #description of each of the methods and attribute
#print(len(fruit))
#print("apple" in fruit)

#fruit[0]="coconut"
#fruit.append("lichi")  #add element at the end of the list
#fruit.remove("apple")  
#fruit.insert(0, "guava")  #['guava', 'apple', 'orange', 'mango', 'banana']  
#fruit.sort()   #['apple', 'banana', 'mango', 'orange']  alphabetically
#fruit.reverse()  #['banana', 'mango', 'orange', 'apple']  reversed in the order as placed
#fruit.clear()
#print(fruit.index("mango"))
#print(fruit.count("banana"))

#print(fruit)


"""for x in fruit:
    print(x)"""


fruit = {"apple" ,"orange" , "mango" , "banana", "apple"}

#print(dir(fruit))
#print(help(fruit))
#print(len(fruit))
#print("guava" in fruit)
#fruit.add("pineapple")
#fruit.remove("banana")
#fruit.pop() #removes an element randomly
#fruit.clear()
#print(fruit)

#print(fruit[0])   #'set' object is not subscriptable

#No duplicate  {'orange', 'apple', 'mango', 'banana'}


fruit=("apple" ,"orange" , "mango" , "banana","mango")  
#print(dir(fruit))
#print(help(fruit))
#print(len(fruit))
#print("guava" in fruit)
#print(fruit.index("mango"))
#print(fruit.count("banana"))


print(fruit)

