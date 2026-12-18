class employee:
    def __init__(self):
        print("constructor of employee")

class manager(employee):
    def __init__(self):
        super().__init__()
        print("constructor of manager")

class programmer(manager):
    def __init__(self):
        super().__init__()
        print("constructor of programmer")

s = programmer()