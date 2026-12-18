class Animal:
    def voice(self):
        print("Animal makes voice")

class Pets(Animal):
    pass

class Dog(Pets):

    @staticmethod
    def bark():
        print("Bow Bow!")

dog = Dog()
dog.bark()