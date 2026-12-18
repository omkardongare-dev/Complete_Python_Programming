try:
    a = int(input("Enter a number: "))
    b = int(input("Enter a number: "))

    result = a/b

except ZeroDivisionError as e:
    print("Cannot divide by zero")

print(result)