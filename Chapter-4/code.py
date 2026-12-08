'''         List Are Mutable      '''
list = ["apple", "bannas", "murgi", 12, 32.5, "hello"]
list1 = ['apple', 'banana', 'murgi', 12, 32.12, 'hello']

print(list)
print(list1)

''' LIST are accesing by index '''
#lenth of LIST

print(len(list))
print(len(list1))

print(list[0])
print(list1[5])
#print(list[12]) error
#print(list1[12]) error

'''                         List Methods            '''

print("\n")

l0 = [1,23,20,19,15,14,13,11]

# l1 = l0.sort() # mistake it's not going to return any data, as we know
# list are mutable mean it's going to change on the original data/veriable
# not going to return the changing data It will return none after doing 
# the work the like string we have did 
l0.sort() 
print(l0)

# print(l0.reverse()) # .reverse() flips the order of l0 right then and there.
# It also returns None
# Therefore, passing it directly into print() outputs None
l0.reverse()
print(l0)

