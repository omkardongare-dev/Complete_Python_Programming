l = [2, 43, 566,7888]

# index = 0
# for i in l:
#     print(f"The item number at index {index} is {i}")
#     index += 1

# this can be simplified using enumerate function.

for index, item in enumerate(l):
    print(f"The item number at index {index} is {item}")
