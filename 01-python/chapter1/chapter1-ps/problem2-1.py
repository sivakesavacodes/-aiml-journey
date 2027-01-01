#here by using an ai toll i imported the code to print the contents 


import os

# specify the directory path
directory_path = "/"

# get the list of files and folders
contents = os.listdir(directory_path)

# print each item
for item in contents:
    print(item)
