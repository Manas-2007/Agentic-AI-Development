import os
from pathlib import Path
# Reading a data from file (Read data from the Existing File ONLY)
with open("New.txt","r") as file:
    data=file.read()
    print(data)

# creating a new file (Automatically create a new file if it doesn't exists)
with open("New.txt","w") as file:
   file.write("Good Morning\n")
   file.write("How are you dear??\n")
   file.write("I Hope you are Fine....")

# appending a data into file (Add New data in existing data)
with open("New.txt","a") as file:
    file.write("APPENDED TEXT 1\n")
    file.write("Thank You for Appending the Text...")


# Writing in existing file delete the old content and insert new file appending add to last of the text 
with open("New.txt","w") as fl:
    fl.write("Good Morning\nThis is my write operation...")

# File system operations
print("Current Working Directory :\n")
print("Using OS Module : ",os.getcwd())
print("Using Pathlib Module : ",Path.cwd())

    