word = "Donkey"

with open("Chapter-09 Problems/file.txt", "r") as f:
    content = f.read()

contentNew = content.replace(word, "#####")

with open("Chapter-09 Problems/file.txt", "w") as f:
    f.write(contentNew)