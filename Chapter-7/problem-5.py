'''
Write a program to find the sum of first n natural numbers using while loop. 
'''
number = int(input("Enter Your Number : "))
sum = 0
i = 1
while( i <= number ):
    sum = sum + i
    i += 1
print(f"First {number} natural numbers sum using while loop = {sum}")