class employee:
    name = "omkar"

    def show(self):
        print(f"The name of employee is: {self.name}")

class programmer(employee):
    language = "python"

    def showlanguage(self):
        print(f"He knows the language: {self.language}")

class manager(programmer):
    project = "Website Development"

    def showproject(self):
        print(f"He work on the project: {self.project}")

a = manager()

a.show()
a.showlanguage()
a.showproject()