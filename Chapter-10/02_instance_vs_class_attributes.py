class Employee:
    subject = "python"       # This is a class attribute
    salary = 1200000

omkar = Employee()
omkar.subject = "Java"    # This is an instance attribute
print(omkar.subject, omkar.salary)

