'''
Write a program to find whether a given username contains less than 10 
characters or not. 
'''

'''
One thing I have failed multiple times in this task... 
I tried converting string values repeatedly, which is not possible. 
You cannot directly convert a regular string value into an 
integer in Python. However, if we want, we can calculate the 
length of the string using the len() function
'''

username = input("Enter Your User Name : ")

if( len(username) < 10 ):
    print("Name must be at least 10 characters.\nEnter your name one mroe time !")
else:
    print("Your name is correct!")
