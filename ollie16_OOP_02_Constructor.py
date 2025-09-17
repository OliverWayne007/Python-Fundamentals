print()

class Employee:

    def  __init__ (self):
        print("I am a default constructor !!!" , '\n')

    def __init__(self , fname , lname , eid):
        print("I am a parameterized constructor !!!" , '\n')
        self.first_name = fname
        self.last_name = lname
        self.employee_id = eid
        self.email = self.first_name + self.last_name + "@company.com"

    def getEmployeeDetails(self):
        print("First Name: " , self.first_name , '\n')
        print("Last Name: " , self.last_name , '\n')
        print("Full Name: " , self.full_name() , '\n')
        print("Employee ID: " , self.employee_id , '\n')
        print("Email: " , self.email , '\n')
    
    def full_name(self):
        return self.first_name + " " + self.last_name



emp1 = Employee("Oliver" , "Queen" , 20115016)

emp1.getEmployeeDetails()

print()

emp2 = Employee("Bruce" , "Wayne" , 20115012)

emp2.getEmployeeDetails()

# emp3 = Employee()  # TypeError: Employee.__init__() missing 3 required positional arguments: 'fname', 'lname', and 'eid'