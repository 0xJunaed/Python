'''
                                    Functions Explaintion ...........
'''

'''
    Syntax :
            def var_name():  || var_name: python variable rules onujai name dite hobe 
                statement

            def function_name(parameters):
                    # Function body
                    return result


'''

def func1(): # This is called function defination.
    print("Hello madarbod!")

func1() # This is called function call. 


# Quick Quiz:  Write a program to greet a user with “Good day” using functions.

def greet():
    print("Good Day !")

greet()

'''
TYPES OF FUNCTIONS IN PYTHON :

    There are two types of functions in python: 

                • Built in functions (Already present in python) 
                        : Examples of built in functions includes len(), print(), range() etc. 
                • User defined functions (Defined by the user) 
                        : The func1(), greet() function we defined is an example of user defined function. 
                        : Right now What I just defined is a user-defined function


'''
'''
            FUNCTIONS WITH ARGUMENTS 

             IMPORNTAN : Whne we pass any value we calle this valu's ARGUMENTS 
                            ex : gr = greet("Junaed") || "Junaed" is an a ARGUMENTS

                        But when it's come on the def function we call this valu's PARAMETER
                            ex : def greet(name = "stranger") || "stranger" is an a PARAMETER

'''

def greet(name):
    gt = (f"Good Morning {name} Sir")
    return gt

gr = greet("Junaed")
print(gr)

#                   DEFAULT PARAMETER VALUE 

# we can set a default PARAMETER in a function 
# If we specify name = “stranger” in the line containing def, function
# this value will be used if there is no argument is passed.

def greet(name = "stranger"): 
    print(f"Good Morning {name} Sir") # This time, instead of returning any value (variable), I directly printed it
    

greet() # Here, no argument was passed, so the default parameter value will be printed
greet("Junaed") # The name will be "Junaed" inside the function body (passed value)


