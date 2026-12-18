from random import randint

class train:
    def __init__(self, trainNo):
        self.trainNo = trainNo

    def book(self, fro, to):
        print(f"Ticket is book in Train no: {self.trainNo} from {fro} to {to}")

    def getstatus(self):
        print(f"Train no: {self.trainNo} is running on time")

    def getFare(self, fro, to):
        print(f"Ticket is book in Train no: {self.trainNo} from {fro} to {to} is {randint(111, 5555)}")


t = train(12662)
t.book("pune", "mumbai")
t.getstatus()
t.getFare("pune", "mumbai")