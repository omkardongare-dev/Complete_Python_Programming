words = ["Donkey", "animal", "very"]

with open("Chapter-09 Problems/file.txt", "r") as f:
    content = f.read()

for word in words:
    content = content.replace(word, "#" * len(word))

with open("Chapter-09 Problems/file.txt", "w") as f:
    f.write(content)