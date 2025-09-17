print()

my_list = [10 , 9 , 8 , 7 , 5 , 4 , 3 , 2 , 1]

print("my_list: " , my_list , '\n')

# Using the reverse() method:
# The reverse() method reverses the elements of a list in-place, meaning it modifies the original list.

my_list.reverse()

print("my_list: " , my_list , '\n')

# Using slicing:
# You can create a reversed copy of the list using slicing. This leaves the original list unchanged.

my_list_reversed = my_list[ : : -1]

print("my_list_reversed: " , my_list_reversed , '\n')

# Using the reversed() function:
# The reversed() function returns a reverse iterator, which you can convert into a list if needed.
# It does not reverse the elements of the list in-place.

reversed_iterator = reversed(my_list)

reversed_my_list = list(reversed_iterator)

print("my_list: " , my_list , '\n')

print("reversed_my_list: " , reversed_my_list)

print()