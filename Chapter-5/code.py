#Dictionarie

'''Dictionarie are "mutable" that's mean if we want
     we can change the value's
    also it's indexed, we can duplicate value's 
    but we cannot deplicate the Key's'''

dic = {"name":"Junaed-Islam", 
       "from":"DHAKA",
        "marks": 68,
        "education":"SSC Pass"} 

# one more thing in "Dictionarie" we can create list if we want EXAMPLE :

dico = {"name":"Junaed-Islam", 
       "from":"DHAKA",
        "marks":[58,98,66]}

print(dic)
print(dico)
print()
#dic.items() not possible this way bc it's return a value !

print(dic.items()) # What does the "items" method do?
# It returns a dynamic view of all key-value pairs as a list of tuples.
# Example: [('key1', 'value1'), ('key2', 'value2')]

print()

print(dic.keys()) #"keys" function are used to know the key's in dictionarie
'''
print(dic.keys(68)) # we can't access key's by  using value assigned by key's 
print(dic.keys("SSC Pass"))

'''
print("")

dic.update({"name":"Jonaed-Islam"}) # Rule : variable.update({key:value})
print(dic)
#we can't update and print at the same time
#tha't why output will show "None".. 
print(dic.update({"name":"Juned-Islam"}))
# BUT the function will work and update the dic!
print(dic)

'''we can't change the key's
 But we can change only key's values '''

# Instead of changing the key, we can add a new value to the dictionary.

'''FUN fact we can use "dic.update({})" function to 'ADD a NEW' value in the 
 dictionarie 
'''
dic.update({"Name":"Juned-Islam"}) #Example there value is same but the key have captial character
print(dic) # we will see a new entity at the end mean it didn't change the key of privous one
# rather then it added new item on the dic.
print("")

print(dic.get("name")) # using veriable.get function 
# we can know the key's pairs values
print(dic.get("marks"))
print(dic.get("DHAKA")) # But this is not possible we 
# can't get key's by using values pairs
print(dic.get(68))#Answer will come allways "None"

# dic.clear() # this will clear all the item and value have on the list 
print(dico) # as we can see

dico.pop("from") # pop are used to delete any key and item 
print(dico)
disco = dic.copy() # copy are used copy are dic. this reutrn the copy ..
print(disco)