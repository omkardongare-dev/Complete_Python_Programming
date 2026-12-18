class employee:
    a = 4

    @classmethod
    def show(cls):
        print(f"The class attribuate of a is {cls.a}")

o = employee()
o.a = 45

o.show()