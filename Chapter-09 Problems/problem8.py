with open("Chapter-09 Problems/this.txt") as f:
    content = f.read()

with open("Chapter-09 Problems/this_copy.txt", "w") as f:
    f.write(content)