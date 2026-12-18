from random import randint

class train:
    def __init__(slf, trainNo):
        slf.trainNo = trainNo

    def book(slf, fro, to):
        print(f"Ticket is book in Train no: {slf.trainNo} from {fro} to {to}")

    def getstatus(slf):
        print(f"Train no: {slf.trainNo} is running on time")

    def getFare(slf, fro, to):
        print(f"Ticket is book in Train no: {slf.trainNo} from {fro} to {to} is {randint(111, 5555)}")


t = train(12662)
t.book("pune", "mumbai")
t.getstatus()
t.getFare("pune", "mumbai")