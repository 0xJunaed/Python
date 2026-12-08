''' Write a program to print the following star pattern. 
  * 
 *** 
*****   for n = 3
'''

'''
                     solving with For Loop !
'''






n = int(input("Enter your number : "))

# for i in range(1,n+1):
#     s = i*2-1
#     print(' '*(n-i) + '*'*s)

# for i in range(0,n+1): we know in range function value take n-1 but we want full n value that's why n+1
#     print(' '*(3-i) + '*'*(i*2-1))
    
'''
Bettter verison !!!

'''

for i in range(1,n+1): # Start from 1 to include 3 rows
# print the space :
    print(' '*(n-i),end="") # [ end="" ] Avoid the newline after spaces
# print the star :
    print('*'*(i*2-1))  # Print odd number of stars for each row

'''
end=" ": Prevents the spaces and stars from printing on different lines.
'''

'''
                            Soling with While loop !
'''

i = 1

while( i <= n):
    # print the space
    print(" "*(n-i), end="")
    # print the star
    print("*" * (i*2-1))
    i += 1


# another to solve :)
# n = int(input("Enter your number : "))

# i = 1
# for star in range(1, n+1):
#     print(" "*(n-star),end="")
#     if star == 1 :
#         print("*"*star)
#     else : 
#         print("*"*(star+i-1))
#     i += 1
