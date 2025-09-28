# Writing to a file
file = open("newFile.txt", "w")
file.write("My name is Hoastone")
file.write("\nI am learning Python")


#appending to a file
file = open("newFile.txt", "a")
file.write("\nI am learning Python")
file.write("\nI am enjoying it")

#reading a file
file = open("newFile.txt", "r")
content=file.read()
print(content)

#error handling
try:
    file = open("newFile.txt", "r")
    content=file.read()
    print(content)
except FileNotFoundError:
    print("File not found. Please check the file path.")