from functools import reduce

l = [234, 5443, 85, 58, 345, 8545, 234, 8375, 99375]

def greater(a, b):
    if(a>b):
        return a
    return b

print(reduce(greater, l))