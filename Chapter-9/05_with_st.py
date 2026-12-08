'''
from 01 to 04 problem we used long command to work with write, print, read, append in file 
but now we are going to use a easy formate where we don't need to take to much presure and 
don't need write long command don't need to close file always after the work
Now we are going to use
WITH STATEMENT
'''


# file = open("with_file.txt")

# text = file.read()

# print(text)

# file.close()

#The same can be written using with like this: 
# The best way to open and close the file automatically is the with statement. 

with open("with_file.txt") as file:
    print(file.read()) # file get close automaticaly when you get out from the tab !

print("Now you are out of the file")
#Mean when you get out from the 'with' function the file will get close automaticaly

# you don't have to explicity close the file 

# You can now use multiple context managers in a single with statement more cleanly 
# using the parenthesised context manager 

with ( 
open("file_1.txt") as f1, 
open("file_2.txt") as f2 ):
    print(f1.read())
    pass 
# Process files