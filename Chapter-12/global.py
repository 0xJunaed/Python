'''
‘global’ keyword is used to modify the variable outside of the current scope. 

'''
# a = 89 # this a veriable is global veriable you can access this veriable from anywhere in ths code
# #  we can access this veriable inside any function.

# def fun():
#     a = 3 # there a is a local veriable for this function 
#     # ei a veriable and upor er a veriable both are differnt tai 2tar output and value assing
#     # alada kore hoiy
#     print(a)
# fun()
# print(a)

a = 89 

def fun():
    global a 
    a = 3 # there a now will be a global veriable 
    print(a)

fun()
print(a)