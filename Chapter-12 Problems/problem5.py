n = int(input("Enter a number: "))


table = [n*i for i in range(1, 11)]
print(table)

with open("Chapter-12 Problems/tables.txt", "a") as f:
    f.write(f"{str(table)} \n")