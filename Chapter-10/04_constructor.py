class Employee:
    # language = "python"       # This is a class attribute
    # salary = 1200000

    def __init__(self, name, salary, language):                # dunder method which is automatically called
        self.name = name
        self.salary = salary
        self.language = language
        print("I am creationg an object")

omkar = Employee("Omkar", 1300000, "java")
print(omkar.name, omkar.salary, omkar.language)
