class demo:
    a = 4

o = demo()
print(o.a) # prints the class attributes because instance attribute is not present.

o.a = 0        # Instance attribute is set
print(o.a)  # prints the Instance attributes because instance attribute is present.