'''
1. Write a program to print multiplication table of a given number using for loop. 
'''


number = int(input("Enter Your Number For Multification : "))

for value in range(1,11):
    print(f"{number} X {value} = {number*value}")

else:
    print("Multification is done bro !")

