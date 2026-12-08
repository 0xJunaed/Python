'''
Write a program to find whether a given number is prime or not.
'''

number = int(input("Enter Your Numbe : "))

for value in range(2, number):
    if ((number%value) == 0):
        print("This number is not prime ")
        break
else:
    print("This number is prime")