'''
. Write a program to calculate the factorial of a given number using for loop.
'''
# First understand what is factorial number how to calculate it
# Then the code will becaome easay ! 


number = int(input("Enter your number : "))
given = 1
for item in range(1,number+1):
    given = given*item
else:
     print(f"{number}! = {given}")


'''
        Solving this problem in While Loop !!
'''

number = int(input("Enter Your Number : "))

take = 1
Value = 1
while (take <= number):
    Value = Value*take
    take += 1
else:
    print(f"{number}! = {Value}")