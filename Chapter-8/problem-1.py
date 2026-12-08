'''
                    Write a program using functions to find greatest of three numbers. 
'''


n1 = int(input("Enter a number : "))
n2 = int(input("Enter a number : "))
n3 = int(input("Enter a number : "))

def greatest(n1,n2,n3):

    if (n1 > n2 and n1 > n3):
        print(f"The Greatest Number is : {n1}")
    elif (n2 > n1 and n2 > n3):
        print(f"The Greatest Number is : {n2}")
    else:
        print(f"The Greatest Number is : {n3}")

# print(greatest(n1,n2,n3))
'''
The reason you're getting None at the end of your program
is that the greatest function does not explicitly returnany
value. Instead, it only prints the result using print.When
you call print(greatest(n1, n2, n3)), the greatest function
itself returns None (the default return valueof any Python
function without a return statement).
'''
greatest(n1, n2, n3) # this way there will be no problem 

#           Use return instead of print


def greatest(n1, n2, n3):

    if ( n1 > n2 and n1 > n3):
        return (f"The Greatest Number is {n1}")
    elif ( n2 > n1 and n2 > n3):
        return (f"The Greatest Number is {n2}")
    else:
        return (f"The Greatest Number is {n3}")
    
print(greatest(n1, n2, n3))

