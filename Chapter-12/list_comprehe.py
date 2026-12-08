'''
List Comprehension is an elegant way to create lists based on existing lists.
'''

mylist = [1, 2, 9, 5, 3, 6]

squaredList = []
for item in mylist:
    squaredList.append(item*item) # 1*1, 2*2, 9*9, 5*5, 3*3, 6*6
print(squaredList)
# we could have done this easily in one line using List Comprehension

squaredList = [i*i for i in mylist] # 1*1, 2*2, 9*9, 5*5, 3*3, 6*6
print(squaredList) # we got the same thing as before so list comprehension is an
# easy way to do this  