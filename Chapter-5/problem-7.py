'''
Q : If the names of 2 friends are same; what will happen
    to the program in problem 6?

A : Nothing!! if the key is same are entered then
    key value's will get upgraded 
    same name : same value entered multipale time then 
    just as the name value will get upgrad multipale time
    *Key's never can be duplicate. same name e shudo 1ta key
    thakte parbe "Dictionarie" modde ...
    *Value duplicate thakte parbe jodi key's differnt thake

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

print(dic)