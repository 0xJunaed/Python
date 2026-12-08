import os
print(os.getcwd())  # Shows the current directory

#Python has an open() function for opening files. It takes 2 parameters:  filename and mode
#on defual f = open("file.txt") open with  r = read mode "r" 
f = open("file.txt","r") # open() function helps us to open any file 
# in f veriable we opened file.txt

text = f.read()# with the help of read() function we read the file inside f veriable
# and we save the read file inside the text veriable.

print(text)# now we are printing the text veriable where we save the read of file.txt

f.close()# and then most important thing to close the file after the work 
# most imprtanly we must should close the file after our work has done or it will continuously hold our memory block on ram 











