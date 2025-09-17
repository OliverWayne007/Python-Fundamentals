# String Methods in Python

print()

name = "OliverQueen007"

print(len(name)) # For finding the length of the string

print(name.isupper())  # To check if the string is in the upper-case or not

print(name.islower())  # To check if the string is in the lower-case or not

print(name.find('e'))   # To find the first occurrence of a substring of the string

print(name.index('rQueen'))  # To find the starting index of a substring if it exists

print(name.isdigit())   # To check if the string is comprises of only digits

print(name.isalpha())   # To check if the string is made up of only alphabets

print(name.isalnum())   # To check if the string consists of only alpha-numeric character

print()

# --------------------------------------------------------------------------------------------------------------------------

# Strings are immutable in python

full_name = "Oliver"

print("full_name: " , full_name , '\n')

print("full_name + ' Queen': " , full_name + " Queen" , '\n')

print("full_name: " , full_name , '\n')

full_name = full_name + " Queen"

print("full_name: " , full_name , '\n')

print()

# --------------------------------------------------------------------------------------------------------------------------

# NOTE: id(str) represents the memory location to which str is pointing

str1 = "Bruce Wayne"

print("str1: " , str1 , '\n')

print("id: " , id(str1) , '\n')

print("id_type: " , type(id(str1)) , '\n')

print()

str2 = "Bruce Wayne"

print("str2: " , str2 , '\n')

print("id: " , id(str2) , '\n')

print("id_type: " , type(id(str2)) , '\n')

print()

str3 = str1

print("str3: " , str3 , '\n')

print("id: " , id(str3) , '\n')

print("id_type: " , type(id(str3)) , '\n')

print()

print(id(str1) == id(str2))
print(id(str1) == id(str3))
print(id(str2) == id(str3))

print()

# Changing str2

str2 = "Oliver Queen"

print("str2: " , str2 , '\n')

print("id: " , id(str2) , '\n')

print("id_type: " , type(id(str2)) , '\n')

print()

# Changing str3

str3 = "Oliver Queen"

print("str3: " , str3 , '\n')

print("id: " , id(str3) , '\n')

print("id_type: " , type(id(str3)) , '\n')

print()

print(id(str2) == id(str3) , '\n')