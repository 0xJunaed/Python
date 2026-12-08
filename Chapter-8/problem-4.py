'''
                Write a recursive function to calculate the sum of first n natural numbers. 
'''


n = int(input("Enter a number : "))

def recursive(n):
    # Base case: if n is 0 or 1
    if (n == 0 or n == 1):
        return n
    else:
        # Recursive case: n + sum of first (n-1) numbers    
        return (n + recursive(n-1))
    
result = recursive(n)
print(f"The sum of the first {n} natural numbers is: {result}")