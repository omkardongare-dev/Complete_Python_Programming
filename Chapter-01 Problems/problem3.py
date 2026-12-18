import os

# Specify directory path
path = "/"

# Get contents of directory
contents = os.listdir(path)

# Print directory contents
print("Contents of Directory:")

for item in contents:
    print(item)
