"""
No, tuples in Python are immutable. This means their contents 
cannot be changed, added, or removed after creation. Once a 
tuple is created, its elements cannot be modified
"""
empty = ()
element = (1) # tuple with only one element needs comma ?
# yes element veriable can't be a tuple !
element1 = (2,) # this is a tuple 
print(f"without using comma : {element}")
print(f"using comma : {element1}")
 
tuple = (1, 3, 2, 5, 3, 6)
print(f"tuple : {tuple}")

item = tuple.count(2) # count() return the value
print(f"counting the number 2 have on the tuple : {item}")

index = tuple.index(5) # going to tell the index 
print(f"The index of 5 in tuple : {index}")

print(f"The index of 6 in tuple : {tuple.index(6)}") # another way