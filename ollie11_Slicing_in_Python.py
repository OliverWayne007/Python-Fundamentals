print()

# Slicing in Python is a powerful technique for extracting a portion of a sequence (such as a list, tuple, or string) by specifying a range of indices. Slicing allows you to create a new sequence that is a subset of the original sequence. The basic syntax for slicing is [start:stop:step], where:

# start is the starting index (inclusive). If omitted, it defaults to 0.
# stop is the stopping index (exclusive). If omitted, it defaults to the end of the sequence.
# step is the step or stride value, indicating how many elements to skip between each slice. If omitted, it defaults to 1.

# Syntax: my_sliced_list = my_list[start : stop : step]

# Note : By default : start = 0 ; stop = len(my_list) ; step = 1.

my_list = ["Oliver Queen" , "Bruce Wayne" , "Matt Murdock" , "Tony Stark" , "Barry Allen" , "Michael Scofield"]

slice1 = my_list[0 : 3]

print(slice1 , '\n')

slice2 = my_list[ : : 2]

print(slice2 , '\n')

slice3 = my_list[ : : 3]

print(slice3 , '\n')

slice4 = my_list[ : : 4]

print(slice4 , '\n')

slice5 = my_list[ : : 5]

print(slice5 , '\n')

slice6 = my_list[ : : 6]

print(slice6 , '\n')

slice7 = my_list[ : : -1];

print(slice7 , '\n')

slice8 = my_list[ : : -2]

print(slice8 , '\n')

# Key points to remember when using slicing:

# The start index is inclusive, while the stop index is exclusive.

# If you omit start, it defaults to 0; if you omit stop, it defaults to the end of the sequence.

# Negative indices count from the end of the sequence, with -1 representing the last element.

# The step value determines how many elements are skipped. A positive step moves forward, and a negative step moves backward through
# the sequence.

# Slicing creates a new sequence; it doesn't modify the original one.

# Slicing is a versatile and handy feature in Python for working with sequences, allowing you to extract and manipulate portions 
# of data with ease.