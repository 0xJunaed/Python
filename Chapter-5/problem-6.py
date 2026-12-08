'''
Create an empty dictionary. Allow 4 friends to enter their favorite language as 
value and use key as their names. Assume that the names are unique. 
'''

dic = {}

name = input("Enter your name 1st : ")
value  = input("Enter your favorite language 1st : ")
dic.update({name:value})

name = input("Enter your name 2nd : ")
value  = input("Enter your favorite language 2nd : ")
dic.update({name:value})

name = input("Enter your name 3rd: ")
value  = input("Enter your favorite language 3rd: ")
dic.update({name:value})

name = input("Enter your name 4th: ")
value  = input("Enter your favorite language 4th: ")
dic.update({name:value})



print(type(dic))
print("")
print(dic)