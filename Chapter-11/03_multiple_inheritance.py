class employee:
    name = "Omkar"
    company = "Google"
    salary = 1500000

    def show(self):
        print(f"The name of the employee is {self.name} in company {self.company} and the salary is {self.salary}")

class coder:
    language = "Python"

    def Printlanguage(self):
        print(f"out of all languages here is your language: {self.language}")

class programmer(employee, coder):
    company = "Microsoft"

    def showlanguage(self):
        print(f"The name is {self.company} and he is good with {self.language} language")

a = programmer()
a.show()
a.Printlanguage()
a.showlanguage()