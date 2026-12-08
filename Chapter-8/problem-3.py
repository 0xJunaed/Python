'''
                How do you prevent a python print() function to print a new line at the end. 
'''

# simple task we end"" parameter 


#Without prevent print() function new line 
print("Good Morning ")
print("Junaed sir")
print("..")

''''
            By default, the Python print() function adds a newline character (\n)
            at the end of its output. To prevent this, you can use the end"" parameter
            of the print() function. By setting end to an empty string or another
            custom value.
'''

#By prevent print() function new line 
print("Good Morning ", end="")
print("Junaed sir", end="")
print("..")

print("Loading", end="...")
print("Done")  # Output: Loading...Done

