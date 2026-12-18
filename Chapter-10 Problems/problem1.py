class programmer:
    company = "Microsoft"

    def __init__(self, name, salary, pin):
        self.name = name
        self.salary = salary
        self.pin = pin

p = programmer("Omkar", 1300000, 411048)
print(p.name, p.company, p.salary, p.pin)

s = programmer("Sakshi", 1100000, 511068)
print(s.name, s.company, s.salary, s.pin)