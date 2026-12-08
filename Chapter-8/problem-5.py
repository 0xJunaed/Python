'''
                Write a python function to print first n lines of the following pattern: 
*** 
**    for n = 3            
*                 
'''

n = int(input("Enter a number : "))

def lines(n):
    for i in range(0,n+1):
        print("*" * (n-i) )

lines(n)


# Not possible !!!!
# def line(n):
#     for i in range(n+1):
#         return "*" * (n-i)
# print(f"First {n} lines :")
# print(line(n))  