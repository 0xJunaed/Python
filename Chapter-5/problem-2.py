# Write a program to input eight numbers from the user and 
# display all the unique numbers (once).

s = set()

n = input("Enter your number : ")
s.add(n)
n = input("Enter your number : ")
s.add(n)
n = input("Enter your number : ")
s.add(n)
n = input("Enter your number : ")
s.add(n)
n = input("Enter your number : ")
s.add(n)
n = input("Enter your number : ")
s.add(n)
n = input("Enter your number : ")
s.add(n)

print(s)
print(type(s))

print("")
''' Ther is a problem . 'set' are taking all "input" as a 'string' and saving them.
    that's why we are not seeing the set value in orders
    aslo we know that in pyhton on defualtly "input" take the value a string 
    we have two option :
        1. when we are taking values from the user . 
            we should take the value as a integer.
            ex : n = int(input("Enter your number : "))
        2. Or at the time of adding we should add a 
            integer in the set.
            ex : s.add(int(n)) (type casting)
'''

s.clear()

n = int(input("Enter your number : ")) # Option 1.
s.add(n)
n = int(input("Enter your number : ")) # Option 1.
s.add(n)
n = int(input("Enter your number : ")) # Option 1.
s.add(n)
n = int(input("Enter your number : ")) # Option 1.
s.add(n)
n = input("Enter your number : ") # Option 2.
s.add(int(n))
n = input("Enter your number : ") # Option 2.
s.add(int(n))
n = input("Enter your number : ") # Option 2.
s.add(int(n))

print(s)