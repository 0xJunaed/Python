'''
        Recursion is a function which calls itself. 
            It is used to directly use a mathematical formula as function.  

'''

''''
factorial(5)
→ 5 * factorial(4)
  → 4 * factorial(3)
    → 3 * factorial(2)
      → 2 * factorial(1)
        → 1 (base case)
      ← 2 * 1 = 2
    ← 3 * 2 = 6
  ← 4 * 6 = 24
← 5 * 24 = 120

'''

# factorial(n) = n x factorial (n-1) 

# def factorial(n):

#     if ( n == 1 or n == 0 ): # base condition which doesn’t call the function any further 
#         return 1
#     else :
#         return n*factorial(n-1) # making logic to call function itelf
    

# take = int(input("Enter a number : "))

# print(f"The factorial of this number is : {factorial(take)}")

def countdown(n):
    # Base case
    if n == 0:
        print("Blast off! 🚀")
        return
    
    # Current step
    print(f"{n}...")
    
    # Recursive call
    countdown(n - 1)

# Try it out
# countdown(10)
time = int(input("Enter your CountDown time : "))
countdown(time)


