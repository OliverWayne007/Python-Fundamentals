# Typecasting in Python

print()

# Typecasting float to integer
age = int(123.55) + 1   
print(age , " and " , "the type of age is: " , type(age))

print()

# Typecasting string to integer
weight = "60"
weight = int(weight) * 2
print("Weight: " , weight , " and " , "the type of weight is: " , type(weight))

print()

# input() always takes any input given by the user as a string
num1 = (input("Enter the value of num1: "))
num2 = (input("Enter the value of num2: "))
sum = num1 + num2
print()
print("The sum of num1 and num2 is: " , sum , " and " , "the type of sum is: " , type(sum))

print()

# Converting the input given by the user to int
num1 = int(input("Enter the value of num1: "))
num2 = int(input("Enter the value of num2: "))
sum = num1 + num2
print()
print("The sum of num1 and num2 is: " , sum , " and " , "the type of sum is: " , type(sum))

print()

# Converting one input given by the user to integer and leaving the other user input as a string
# num1 = int(input("Enter the value of num1: "))
# num2 = input("Enter the value of num2: ")
# sum = num1 + num2   # This throws an error !!!
# print("The sum of num1 and num2 is: " , num1 + num2 , " and " , "the type of sum is: " , type(sum))

# print()

# Converting the input given by the user to float
num1 = float(input("Enter the value of num1: "))
num2 = float(input("Enter the value of num2: "))
sum = num1 + num2
print()
print("The sum of num1 and num2 is: " , sum , " and " , "the type of sum is: " , type(sum))

print()

# Using expressions inside string in Python ----------------- String Formatting in Python
Food_Amount = float(input("Enter the food amount: "))
Tip_Percent = float(input("Enter the tip percentage: "))
Tip_Amount = Food_Amount * Tip_Percent/100
Total_Bill = Food_Amount + Tip_Amount

print()

# print("The food amount is: " , Food_Amount)
# print("The tip percentage is: " , Tip_Percent)
# print("The tip amount is: " , Tip_Amount)
# print("The total bill is: " , Total_Bill)

print(f'Food Amount:  ${Food_Amount}')
print(f'Tip Percentage:  ${Tip_Percent}')
print(f'Tip Amount:  ${Tip_Amount}')
print(f'Total Bill:  ${Total_Bill}')

print()
