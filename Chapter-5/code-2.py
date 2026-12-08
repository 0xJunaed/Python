'''SETS IN PYTHON.
    IN SET INDEXING IS NOT 
    POSSIBLE...
'''
# Set is a collection of non-repetitive elements. 
# Tha't mean in "set" we can't save duplicate elemnts 

s = set() # a empty set 
print(type(s))
''' To declear a empty "set" rule is simple ( veriabe-name = set())
    you have to declear any "set" under any veriable & use "set()"

'''
# A set is mutable, we can remove or add elements to it

s.add(1)
s.add(2)
s.add(3)
s.add(3)# Example "set" are not allowed repetiton 
s.add(4)
s.add(5)
s.add(5)
s.add(6)
s.add(7)
# s = {8, 9, 10, 11} # also this way we can do 

print(s)

# We can use the 'len' function to find the length of a "set".
# We cannot get the length using indexing because sets do not support indexing.

print(len(s)) # 7 : because there is no indexing the count will be from 1
print("")

#"set" are mutable tha's why we can remove any item from the
#"set" ... to remove any item from the "set" we can use '.remove()' fucntion

# print(s.remove(4)) #at the same time to remove and print the set is not 
# possible because it's mutable mean it going to change the direct source 

s.remove(4)
print(s)
s.remove(5)
print(s)

print("")

#.pop() function

s.pop() #'.pop()' is normal just remove the First item 
# inside the "set" on the other cases we have seen .pop() 
# remove item from the end but on set it will remove from first item
 
print(s)

#.clear() just clear all the item inside the set
s.clear()
print(s)
