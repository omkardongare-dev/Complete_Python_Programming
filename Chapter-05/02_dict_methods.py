marks ={
    "Omkar": 100,
    "Sakshi": 98,
    "Vaishnavi": 95,
    "list": [12, 54, 655, 222],
    0: "Sanika"
}

print(len(marks))

print(marks.items())

print(marks.keys())

print(marks.values())

marks.update({"Omkar": 99, "Mansi": 100})
print(marks)

print(marks["Sakshi"])        # Key missing----> KeyError
print(marks.get("Sakshi1"))          # Key missing----> None

print(marks.pop("Omkar"))