'''
The ‘enumerate’ function adds counter to an iterable and returns it 
'''

l = [3, 513, 53, 55]

# index = 0
# for item in l:
#     print(f"The item number at {index} is {item}")
#     index += 1 
#     # we can do this task more easy way by using enumerate funtion

#  This can be simplified using enumerate function

for index, item in enumerate(l):
    print(f"The item number at {index} is {item}")