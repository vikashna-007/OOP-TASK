class Employee:
    def __init__(self, name, basic_salary):
        self.name = name
        self.basic_salary = basic_salary
    def calculate_salary(self):
        return self.basic_salary
class Developer(Employee):
    def calculate_salary(self):
        return self.basic_salary + self.basic_salary * 20 / 100
class Manager(Employee):
    def calculate_salary(self):
        return self.basic_salary + self.basic_salary * 30 / 100
class Intern(Employee):
    def calculate_salary(self):
        return self.basic_salary + 2000
name1 = input("Enter Developer Name: ")
salary1 = float(input("Enter Basic Salary: "))

name2 = input("Enter Manager Name: ")
salary2 = float(input("Enter Basic Salary: "))

name3 = input("Enter Intern Name: ")
salary3 = float(input("Enter Basic Salary: "))
e1 = Developer(name1, salary1)
e2 = Manager(name2, salary2)
e3 = Intern(name3, salary3)
employees = [e1, e2, e3]
for emp in employees:
    print("\nEmployee Name:", emp.name)
    print("Basic Salary:", emp.basic_salary)
    print("Total Salary:", emp.calculate_salary())
