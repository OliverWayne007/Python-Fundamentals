# Python Refresher

print()

text = "ice cream"
print(text[0])
print(text[0 : 3] , end = "\n")
print(text[4 : ] , end = " ")
print(text[5])
print(text[ : 5])
print()
print("Hello World !!!")

print()

print('My name is "Arpit Singh" !!!' , end = "\n\n")

print('''My name is Oliver Queen !!!
For 5 years I was stranded on a hellish island 
called Lian Yu !!!''')

print()

str1 = "Oliver"
str2 = "Queen"

str3 = str1 + " " + str2
print("My name is " , str3)

print()

str4 = "My age is: "
age = 22
print(str4 + str(age))

print()

# Creating a list
items = ["Oliver Queen" , "Bruce Wayne" , 23 , True]
print(items)

print()

print(items[0] , " " ,  items[1] , " " , items[3])

print()

# lists are mutable
items[3] = "Matt Murdock"

print(items , end = "\n\n")

# In python, strings are immutable

# Accessing a range of elements in a list
print(items[0 : 3])

print()

# Appending an element at the end of a list
items.append("Barry Allen")
print(items)

print()

# Inserting an element at a specific position in the list
items.insert(1 , "Tony Stark");
print(items)

print()

# Creating a list called food
food = ["apple" , "banana" , "mango"]

# Creating a list called bathroom
bathroom = ["shampoo" , "soda" , "soap"]

# Joining the food list and the bathroom list
joint_list = food + bathroom

# Printing the joint_list
print(joint_list)

print()

# Adding orange to the joint_list
joint_list = joint_list + ["orange"]
print(joint_list)

print()

# Finding the length of the joint_list
print(len(joint_list))

print()

# Finding if an element exists in the list
print("mango" in joint_list)

print()

# If - Else statements in python
a = 20
b = 20
if a > b:
  print("a is greater than b")
  print("a > b")
elif a < b:
  print("a is less than b")
  print("a = b")
else:
  print("a is equal to b")
  print("a < b")
print("Iam out of if-else now !!!")

print()

# Dictionaries in python
dict = {"Arrow" : "Oliver Queen" , "Flash" : "Barry Allen" , "Dark Knight" : "Bruce Wayne"}

print(dict)

print()

dict["Daredevil"] = "Matt Murdock"

print(dict)

print()

for key in dict:
  print("Key: " , key , " " , "Value: " , dict[key])

print()

# Deleting Daredevil from the dictionary
del(dict["Daredevil"])

print(dict)

print()

# Traversing through the dictionary using tuples
for key , value in dict.items():
  print("Key: " , key , " " , "Value: " , value)

print()

# Checking if a key is present in the dictionary
print("Daredevil" in dict)

print()

print("Flash" in dict)

print()

# Clearing the entire dictionary
dict.clear()

print(dict)

print()

# Working with tuples in python
point = (1 , 2)
print("x-coordinate: " , point[0] , " " , "y-coordinate: " , point[1])

print()

# Importing the math module of python
import math
print("The square root of 10 is: " , math.sqrt(10))

print()

print(locals())

print()

print(globals())

print()