# Q : Can we have a set with 18 (int) and '18' (str) as a value in it? 
# A : Yes we can

see = set()

# Integer value
see.add(18)
# String value
see.add("18")

print(see)
see.clear()

take = int(input("Entering 18 as a Integer value : "))
#what we are taking value converting into to interger
see.add(take)
take = input("Entering 18 as a String value : ")
# python take any input always as a string
see.add(take)

print(see)