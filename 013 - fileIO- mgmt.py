# File I/O Management
# Writing to a file
with open("test.txt", "w") as f:
    f.write("Hello, World!")

# Reading from a file
with open("test.txt", "r") as f:
    content = f.read()
print(content)

# Appending to a file
# Writing to a file
with open("test.txt", "a") as f:
    f.write("\nAppending this line.")

# Reading from a file
# Reading the file to show the content
with open("test.txt", "r") as f:
    content = f.read()  
print(content)

# Reading the file to show the content
# Reading the file line by line
# Reading the file to show the content
with open("test.txt", "r") as f:
    lines = f.readlines()
print(lines)

# Reading the file line by line
# Reading the file line by line
with open("test.txt", "r") as f:
    for line in f:
        print(line.strip())

# Reading the file line by line
with open("test.txt", "r") as f:
    content = f.read()
print(content)


# after appending
# Reading the file again to show the content
with open("test.txt", "r") as f:
    content = f.read()
print(content)  