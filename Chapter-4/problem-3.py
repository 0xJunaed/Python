# "tuples()" are immutable we can't change the values if we want

tup = (7, 52, 0, 96, 54, 0, 0, 52, 66)
print(tup)

print(tup.count(0))

#tup.count(52) not possible because it's immutable it's going
# to return some data 

print(tup.count(52))


print(tup.index(52)) #by "index" fuction we can access any value's 'index' in tuples
#example we want to know what is the 'index' "96" value is 
print(tup.index(96)) # one more thing "index" always start from '0'

tup[8] = 55
print(tup) # we will get error if we run this code
#BCZ tuples are immutable (which mean can't change the values) 


