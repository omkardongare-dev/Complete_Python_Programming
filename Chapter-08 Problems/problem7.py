
def rem(l, word):
    n = []
    for item in l:
        if item != word:
            n.append(item)

    return n

l = ["Omkar", "Sakshi", "Vaishnavi", "an"]

print(rem(l, "an"))