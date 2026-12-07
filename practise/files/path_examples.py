import os

path = "data.txt"


print(os.path.exists(path))  # Check if path exists
print(os.path.isfile(path))  # Check if path is a file
print(os.path.isdir(path))   # Check if path is a directory
print(os.getcwd())           # Get current working directory
print(os.listdir("."))       # List directory contents