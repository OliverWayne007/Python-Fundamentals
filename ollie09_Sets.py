print()

set1 = {"Oliver Queen" , "Bruce Wayne" , "Matt Murdock" , "Oliver Queen"}

print("set1: " , set1 , " " , type(set1) , " " , len(set1) , '\n')

# Printing the elements of set1 using a for-loop
for item in set1:
    print(item , " ")

print()

set2 = {"Michael Scofield" , "Barry Allen" , "Lucifer Morningstar" , "Oliver Queen"}

print("set2: " , set2 , " " , type(set2) , " " , len(set2) , "\n")

# Combining set1 and set2 and creating a new set3. Both set1 and set2 remain intact and a new set3 is created.
set3 = set1.union(set2)

print("set3: " , set3 , " " , len(set3))

print()

# Combining set1 and set2 and creating a new set4. Here also, both set1 and set2 remain intact.
set4 = set1|set2

# Adding elements to set4
set4.add("Tony Stark")
set4.add("Thomas Shelby")

print("set4: " , set4 , " " , len(set4) , '\n')

# In this case, set3 is updated and the elements of set4 are also added to set3. Here, set4 remains intact.
set3.update(set4)

print("set3: " , set3 , " " , len(set3))

print()

# Creating a new set using the built-in "set" data type
set5 = set()

set5.add(1)
set5.add(2)
set5.add(3)
set5.add(2)
set5.add(1)

print("set5: " , set5 , " " , len(set5) , '\n')

# NOTE: By default, sets are unordered and they do not preserve the order of insertion. They do not store the elements in sorted order.

# Ordered Sets:

# An ordered set is a collection of unique elements where the order of insertion of elements is preserved.
# It ensures that the elements are maintained in the order they were added to the set.
# In Python, you can create an ordered set using a regular dictionary (starting from Python 3.7+) or the collections.OrderedDict class.
# Using a dictionary, you can treat the keys as the elements of the ordered set.

ordered_set = {}

ordered_set["Oliver Queen"] = None
ordered_set["Bruce Wayne"] = None
ordered_set["Matt Murdock"] = None
ordered_set["Tony Stark"] = None

for key in ordered_set:
    print(key , " ")

print()