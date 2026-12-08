valid = "This coupen valid date is 30/1/2025"
# storing something inside a variable name valid 

file = open("valid.txt","w") 
# in file veriable we open valid.txt file in write mode

file.write(valid)
# then we write the veriable 
# (that's mean we just give the name valid veriable
# which we already writed in string formate)
# but if want we can write any string inside the write() function 
file.write("\nHello boshrike")

file.close() 
# and then as a rule's we have to close the file after the work

''''
what ever if we want to do we can do by using write()funciton 
'''
import os
print(os.getcwd())  # Shows the current directory