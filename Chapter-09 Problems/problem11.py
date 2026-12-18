with open("Chapter-09 Problems/old.txt") as f:
    content = f.read()

with open("Chapter-09 Problems/rename_by_python.txt", "w") as f:
    f.write(content)