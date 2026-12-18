a = (45, 3.44, False, "Omkar", "Sakshi")

print(a)
print(len(a))
print(a.count(3.44))

no = a.count(45)
print(no)

i = a.index("Sakshi")
print(i)

print(45 in a) 

sliceed = a[3:5]
print(sliceed)