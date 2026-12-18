class Employee:
    def __init__(self):
        self.name = "Omkar"
        self.salary = 30000

e = Employee()
print(e.name)

del e.name
print(e.name)