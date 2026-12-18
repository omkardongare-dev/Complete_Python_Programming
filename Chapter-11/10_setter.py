class Employee:
    def __init__(self, name):
        self._name = name

    @property         # Defines a Getter
    def name(self):
        return self._name

    @name.setter            # Defines a setter
    def name(self, new_name):
        self._name = new_name


e = Employee("Omkar")
print(e.name)

e.name = "Sakshi"
print(e.name)