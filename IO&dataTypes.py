name = input('Enter your name: ')
print('Hello', name,"! Welcome to this session")

# input() stores the value as string by default
# typecast in into integer to change its type
num = input("Enter Number: ")
print(num)
state = input("Enter the state you live in: ")
print(state)

print("type of num: ", type(num))
print("type of state: ", type(state))

# taking int input
number = int(input("Enter your typecasted integer: "))
print(number, " is of type ", type(number))
print()

# taking float input
numb = float(input("Enter your typecasted integer: "))
print(numb, " is of type ", type(numb))
print()

x, y, z = input("Enter three numbers separated by space: ").split()
print("First number is", x, "which is of type:", type(x))
print("Second number is", y, "which is of type:", type(y))
print("Third number is", z, "which is of type:", type(z))



#String Data type--------
s = 'Welcome to the Geeks Worlds'
print(s)

# check data type 
print(type(s))

# access string with index
print(s[1])
print(s[2])
print(s[-1])


#Word Data type--------
a = []
# Empty list

# list with int values
a = [1, 2, 3]
print(a)

# list with mixed values int and String
b = ["Geeks", "For", "Geeks", 4, 5]
print(b)

# In order to access the list items refer to index number. 
# In Python, negative sequence indexes represent positions
# from end of the array. Instead of having to compute offset 
# as in List[len(List)-3], it is enough to just write List[-3]. 
# Negative indexing means beginning from end, -1 refers to last item, 
# -2 refers to second-last item, etc.


# Tuple Data Type:
# Tuple is an ordered collection of Python objects. 
# The only difference between a tuple and a list is that tuples 
# are immutable. 
# Tuples cannot be modified after it is created.


#-------------------------------------------------------------------


# Truthy and Falsy Values:
# In Python, truthy and falsy values are values that evaluate to 
# True or False in a Boolean context. 
# Truthy values behave like True, while falsy values behave 
# like False when used in conditions.
if 1:
    print("1 is truthy")

if not 0:
    print("0 is falsy")


#------------------------------------------------------------


# initializing empty set
s1 = set()

s1 = set("GeeksForGeeks")
print("Set with the use of String: ", s1)

s2 = set(["Geeks", "For", "Geeks"])
print("Set with the use of List: ", s2)
# Set Data Type:
# In Python Data Types, Set is an unordered collection of data types
# that is iterable, mutable, and has no duplicate elements. 
# The order of elements in a set is undefined though it may consist
# of various elements.

# Create a Set in Python:
# Sets can be created by using the built-in set() function 
# with an iterable object or a sequence by placing the sequence 
# inside curly braces, separated by a ‘comma’. 
# The type of elements in a set need not be the same, various 
# mixed-up data type values can also be passed to the set.

set1 = set(["Geeks", "For", "Geeks"]) #Duplicates are removed automatically
print(set1) 

# loop through set
for i in set1:
   print(i, end=" ") #prints elements one by one
  
# check if item exist in set   
print("Geeks" in set1)


#----------------------------------------------------------------



# Dictionary Data Type (like a hashmap):
# A dictionary in Python is a collection of data values, 
# used to store data values like a map, unlike other Python Data Types, 
# a Dictionary holds a key: value pair. 
# Key-value is provided in dictionary to make it more optimized. 
# Each key-value pair in a Dictionary is separated by a colon : , 
# whereas each key is separated by a ‘comma’.

# Create a Dictionary in Python
# Values in a dictionary can be of any datatype and can be duplicated, 
# whereas keys can’t be repeated and must be immutable. 
# The dictionary can also be created by the built-in function dict().

# Note  - Dictionary keys are case sensitive, the same name but 
# different cases of Key will be treated distinctly. 


# initialize empty dictionary
d = {}

d = {1: 'Geeks', 2: 'For', 3: 'Geeks'}
print(d)

# creating dictionary using dict() constructor
d1 = dict({1: 'Geeks', 2: 'For', 3: 'Geeks'})
print(d1)


# Accessing Key-value in Dictionary
# In order to access items of a dictionary refer to its key name. 
# Key can be used inside square brackets. 
# Using get() method we can access dictionary elements.

d = {1: 'Geeks', 'name': 'For', 3: 'Geeks'}

# Accessing an element using key
print(d['name'])

# Accessing a element using get
print(d.get(3))