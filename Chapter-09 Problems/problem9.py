with open("Chapter-09 Problems/file.txt") as f:
    content1 = f.read()

with open("Chapter-09 Problems/poem.txt") as f:
    content2 = f.read()

if(content1 == content2):
    print("Yes these files are identicle")

else:
    print("No these files are not identicle")