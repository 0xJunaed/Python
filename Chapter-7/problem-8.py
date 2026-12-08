'''
. Write a program to print the following star pattern: 
* 
** 
***      for n = 3 
'''

# Solving with For Loop !

n = int(input("Enter Your number  : "))

for i in range(1,n+1):
#print star
    print("*"*i)


# Solving with While Loop !

i = 1

while( i <= n):
    print("*" * i)
    i += 1


