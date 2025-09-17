# Data-Types in Python

print()

num1 = 10
num2 = 20
sum = num1 + num2
print("The value of sum is: " , sum)
print()

name = "Oliver Queen"
# print("Hello " , name)
print("Hello " + name)

print()

first_name = "Bruce"
last_name = "Wayne"
full_name = first_name + " " + last_name
print("Hello " , full_name , " " , type(full_name))

print()

height = 167.50
print("Height: " , height , " " , type(height))

print()

check = True
print("Check: " , check , " " , type(check))

print()

for i in range (0 , 5):
    print("Hello" , end = " ")

print()
print()

for i in range (0 , 5):
    print("Iteration - " , i , ": ")
    for j in range (0 , 5):
        print("Hello" , end = " ")
    print()

print()

var = None
print("The value of var is: " , var)
print()