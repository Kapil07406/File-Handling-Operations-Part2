# File Handling - More Operations

# Create file
file = open("data.txt", "w")
file.write("Hello\nPython\nStudent")
file.close()

# Read all lines
file = open("data.txt", "r")
lines = file.readlines()

print("Lines in file:")
for line in lines:
    print(line.strip())

file.close()