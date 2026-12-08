

list = [2, 5, 3, 1, 8, 9, 7, ]

print(f"This is the orginal list : {list}")

list.sort()
print(f"This is the sorted list : {list}")

# now going to remove 8 and 9 from the list 
# list.remove(8,9) this not possible bc reomve take only one argument
list.remove(8)
list.remove(9)
print(f"After removing 8 and 9 from the list : {list}")

list.append(8) # add 8 at the end of list indexn
print(f"adding 8 on the list : {list} ")
list.insert(7,3) # add 3 at the index of 7, on the list there 7 is refering the index 
print(list)

list.sort()
print(f"sort the list : {list}")
list.reverse()
print(f"Reverse the list : {list}")

"""
No, lists in Python are mutable, not immutable. 
This means you can modify a list after it has been 
created by adding, removing, or changing elements. 

"""