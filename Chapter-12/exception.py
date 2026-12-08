'''
Exception handling in Python is a mechanism to handle runtime errors gracefully.
It allows you to manage errors and unexpected situations without crashing your program.
The primary constructs used for exception handling in Python are try, except, else, and finally.

Exception Handling: Understanding Error Management in Python
Imagine exception handling as a safety net for your code.
Just like a safety net catches a performer if they fall during a circus act,
exception handling catches and manages unexpected errors that might otherwise crash your program.

'''

# a  = int(input("Hey, Enter a number : "))

# print(a)    # there we are asking for a number from the user . imagine any mistekly user
# enter his name ! user can do any think we can't stop them because they have keyboar 
# they can enter whatever they want 
#    Hey, Enter a numberr : Junaed # user press enter and we got an error!!
#    ValueError: invalid literal for int() with base 10: 'ggg' # but we don't this error come and program
# get crush in fact program should never get crush if program get crush this will be programmer fualt
# because programmer have to do what ever thay can do for not getting crush on the program. some how
#  we have to show user : hey enter a valid number! to remove programmer failure we use Try except :

'''
 try except thing work just like if else functions in if else.
 just same as try except . if try: part working correctly then then except part will not work and ignore . if try: part don't 
 work correctly and get error then except part will work!!
'''

# try : 
#     a  = int(input("Hey, Enter a number : "))
#     print(a) # if i enter any thing nothing will happen i will just get error message but program will not get crush

# except Exception as e:
#     print(e) # print the error ValueError: invalid literal for int() with base 10: '' 

# print("Thank you") # even i enter any thing program will not crush and this statment will run and print "Thank you"


# try : 
#     a  = int(input("Hey, Enter a number : "))
#     print(a) 
# except:
#     print("Invalid word ")# printing the message 

# print("Thank you")

'''
            We can throw a particular type exception.
            We can also specify the exception to catch like below:
            try: 
                # Code 
            except ZeroDivisionError: 
                # Code 
            except TypeError: 
                # Code 
            except: 
                # Code       
            # All other exceptions are handled here. 
'''

'''

Common Built-in Exceptions :
Exception	-- Cause
ValueError	-- Invalid value (e.g., int("abc"))
TypeError	-- Wrong type (e.g., "5" + 3)
IndexError	-- List index out of range
KeyError	-- Dictionary key not found
FileNotFoundError   -- File doesn't exist

For more details read Exception.txt !!

'''

# try : 
#     a  = int(input("Hey, Enter a number : "))
#     print(a) 
# except ValueError as v:
#     print(v)
#     print("Differnt type error we can handle  differnt way")# ValueError happen when in Int we enter string 
#     #   Occurs when a function receives an argument of the correct type but an invalid value
# except Exception as e:
#     print(e)
#     print('''Exception as defualt bolte pari. try jodi wrong hoiy je reason ee wrong hoiye
#     se oi reason ta Exception e print hobe. je error hobe shei error e print hobe : ValueError hole
#     ValueError concept print hobe, TypeError hole TypeError concept print hobe... etc''')

# print("Thank you")


''' 
ei rokom kore je kono error er jonno je kono message show othoba oi error ta user ke show korte parbo
eivabe shob dhoroner error handle kora hoiya thake.. error gulo handle kora hoiye thake je rekom  
code or concept or logic er upor build up kore 
'''



# mone kori user a = 5 and b = 0 dilo so a/b = 5/0 amra error khabo
# # user jekono kisu korte pare jehuto user have keyboard so somehow we have to stop this error how ?
# # yeah this problem can be solved by only try except method.

# try:     
#     a = int(input("Enter a number : "))
#     b = int(input("Enter a second number : "))
#     print((f"The divison a/b is {a/b}"))
# # except Exception as e: # or this one we can use
# except Exception as e: # there we can't use ValueError because there is not ValueError will come 
#     # mone rakhte hobe program crush kora bondo korte chaile je dhoroner error ashbe oi dhoroner error dite
#     # except dite hobe.bhul dile try except kaj korbe na and program crush korbe. jodi na jana thake kon dhoroner
#     # error ashte pare tahole  Exception use korte pari jeita kono error throw korte parbe!!
#     print(e)
# print("But we will use try except raise keyword to force an error!!! ")



# You can manually raise an exception using the raise keyword:
# Force an error using raise:

# a = int(input("Enter a number : "))
# b = int(input("Enter a second number : "))

# if( b == 0):
#     raise ZeroDivisionError("Hey our program is not meant to divide numbers by zero")
# print(f"The Division a/b is {a/b}")
''' 
by using raise program will be crush but we learn program should be the last option for programmer ?
sometimes program should crush why should it happen if your developer is making a mistake then he should
know that he has made a very critical mistake then his program will crush then only he will fix his code.
so that's why we are saying if b value is zero(0) then this a very critical error b value should not be zero
but it is zero  so we will have to raise the error
'''

#  Now try with else ! 
# Sometimes we want to run a piece of code when try was successful. 

# try :
#     a = int(input("Hey, Enter a number : "))
#     print(a)
# except Exception as e:
#     print(e)
# else:
#     print("Executes if the try block does not raise any exceptions.")
#     # if try block is successfully run then it goes inside else
#     #  otherwise if try block get error then it doesn't go inside else 
#     # The else block is optional but helpful for adding logic that should execute only if no exceptions occur.

'''
        TRY WITH FINALLY 
        The finally clause always runs, making it perfect for cleanup operations
        Typically used for cleanup actions (e.g., closing a file).
'''

# try :
#     a = int(input("Hey, Enter a number : "))
#     print(a)
# except Exception as e:
#     print(e)
# finally:
#     print("Always runs, whether an exception happened or not") # finaly always run even if try get error
# # but even we don't use finally: and use print block there will be no defferent both will run same way!
# # so what is main purpose to use this finally: block?

def main():
    try :
        a = int(input("Hey, Enter a number : "))
        print(a)
        return # what does return do ? return help to directly exit from the function right? 
    except Exception as e:
        print(e)
        return 
    # print("does this print block will run just like we are learned that finally: and print block do same work")
    # try to use once print block and once finally: block then see what heppen    
    finally: # but finally: block doesn't give any shit about that. finally always run even there is return! 
        print(" # Always runs, whether an exception happened or not.")
        # if python see return that's mean there no code will run more but finally: block overwrites this thing
        # and say i am finally of this try accept i will definitely run because this is my duty.
        # It runs breaking all the rules

main()
# try:
#     file = open("data.txt", "r")
#     data = file.read()
# except FileNotFoundError:
#     print("File not found!")
# finally:
#     file.close()  # Runs even if an error occurs
#     print("File closed.") # sometimes this use to close any file.  


