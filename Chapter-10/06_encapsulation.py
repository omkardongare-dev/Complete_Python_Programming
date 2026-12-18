class Employee:
    def __init__(self, salary):
        self.__salary = salary

    def get_salary(self):
        return self.__salary

    def set_salary(self, salary):
        if salary > 0:
            self.__salary = salary
        else:
            print("Invalid salary")


e = Employee(30000)

print(e.get_salary())

e.set_salary(40000)
print(e.get_salary())

e.set_salary(-5000)
print(e.get_salary())