

# Create and write data into a file
file = open("sample.txt", "w")

file.write("Welcome to Python File Handling!\n")
file.write("This is my first file handling program.\n")

file.close()

print("Data written successfully.")

# Read the contents of the file
file = open("sample.txt", "r")

print("\nOriginal File Content:")
print(file.read())

file.close()

# Append new data to the existing file
file = open("sample.txt", "a")

file.write("New data appended successfully.\n")
file.write("Python makes file handling easy.\n")

file.close()

print("New data appended successfully.")

# Display updated file content
file = open("sample.txt", "r")

print("\nUpdated File Content:")
print(file.read())

file.close()