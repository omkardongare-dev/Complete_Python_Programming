name = input("Enter your name: ")
marks = int(input("Enter the marks: "))
phone = int(input("Enter phone number: "))

# s = f"The name of the student is {name}, his marks are {marks} and phone number is {phone}"

s = "The name of the student is {}, his marks are {} and phone number is {}".format(name, marks, phone)
print(s)