class Employee:
    language = "python"       # This is a class attribute
    salary = 1200000

    def getInfo(self):
        print(f"The language is {self.language}. The salary is {self.salary}")

    def greet(self):
        print("Good Morning")

omkar = Employee()
# omkar.language = "Java"    # This is an instance attribute

omkar.greet()

# Employee.getInfo(omkar)
omkar.getInfo() 