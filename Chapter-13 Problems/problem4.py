l = [234, 5443, 85, 58, 345, 8545, 234, 8375, 99375]

def divisible5(n):
    if(n%5 == 0):
        return True
    return False

f = list(filter(divisible5, l))
print(f)