'''
        Attempt problem 1 using while loop. 
'''

#Write a program to print multiplication table of a given number using for loop. 

# number = int(input("Enter Your Number For Multification : "))

# for value in range(1,11):
#     print(f"{number} X {value} = {number*value}")
# else:
#     print("Multification is done bro !")

gievn =  int(input("Enter Your Given Number : "))
i = 1
while( i < 11 ):
    print(f"{gievn} X {i} = {gievn*i}")
    i += 1
else:
    print("Tha't the end !")

