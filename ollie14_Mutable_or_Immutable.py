print()

# ------------------------------------------------------------------------------------------------------------------------------

# NOTE: Tuples are immutable in Python

# Paradox
tup = (1 , [2 , 3 , 4] , "Fuck")

# tup[0] = 10    # TypeError: 'tuple' object does not support item assignment

# tup[2][0] = 'f'   # TypeError: 'str' object does not support item assignment

print("tup[1]: " , tup[1] , '\n')

tup[1][0] = 7

print("tup[1]: " , tup[1] , '\n')

print()

# -------------------------------------------------------------------------------------------------------------------------------

# NOTE: Lists are mutable in python

# Paradox
lst = [10 , (1 , 2 , 3) , "Pussy"]

print("lst: " , lst , '\n')

lst[0] = 100

print("lst: " , lst , '\n')

# lst[2][0] = 'F'   # TypeError: 'str' object does not support item assignment

# lst[1][0] = 4   # TypeError: 'tuple' object does not support item assignment