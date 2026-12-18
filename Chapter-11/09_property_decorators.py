class Employee:
    def __init__(self, name):
        self.ename = name

    @property
    def name(self):
        return self.ename


e = Employee("Omkar")

print(e.name)