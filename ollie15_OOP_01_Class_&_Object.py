print()

# Class without __init__ method (or Constructor)

# Creating a class
class Employee:
    pass

# Creating instances of the class
emp1 = Employee()

emp2 = Employee()

# Adding attributes to the instance emp1
emp1.employee_id = 20115016
emp1.first_name = "Oliver"
emp1.last_name = "Queen"
emp1.age = 23
emp1.email = "OliverQueen@company.com"

# Adding attributes to the instance emp2
emp2.employee_id = 20115012
emp2.age = 25
emp2.first_name = "Bruce"
emp2.last_name = "Wayne"
emp2.email = "BruceWayne@company.com"

print("emp1: " , emp1 , '\n')

# Accessing the attributes of instance emp1
print(emp1.employee_id , '\n')

print(emp1.first_name , '\n')

print(emp1.last_name , '\n')

print(emp1.age , '\n')

print(emp1.email , '\n')

print()

print("emp2: " , emp2 , '\n')

# Accessing the attributes of instance emp2
print(emp2.employee_id , '\n')

print(emp2.first_name , '\n')

print(emp2.last_name , '\n')

print(emp2.age , '\n')

print(emp2.email , '\n')
