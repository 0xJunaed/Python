'''
            For Loop !!!
'''

# lie = [20, 50, 60, 40, "Junaed"]

# for item in lie : # Lol Totally lol c theika onek alada for loop pyhton e lol, 
## If you learing Python after completing C, then you would get kind of shock right? LOL :)
#     print(item)

# print("")

'''
The range() function in python is used to generate a sequence of number. 
We can also specify the start, stop and step-size as follows: 
range(start, stop, step_size) 
# step_size is usually not used with range() 
'''


# for variable in range(n): -- Here, whatever value we provide for n, it will print up to "n-1"
# If we give 60, the condition will run up to 59; if we give 6, it will run up to 5

# ....range(60): OR range(0,60): mean the same thing; by default, Python treats range(60): as range(0,60):

# for number in range(10):
#     print(number)

# print("")


'''
How range(start, stop, step_size): are work ?
start = The number where the sequence will begin
stop = The number where the sequence will stop (it stops at n-1, excluding the stop value itself)
step_size = The increment value, which determines how many steps to skip between each number
'''

# Example :

# for value in range(2, 21, 2):
# # Here, the value will start from "2" and will run up to "20" ({n-1} 21-1 = 20)
# # Each value will be counted 2 steps apart. Example: 2 - 4 - 6 - 8 - 10 - 12 - 14 ...
#     print(value)


'''
        FOR LOOP WITH ELSE 
'''

# for value in range(2, 21):
#     print(value)
# else:
#     print("for loop is end is there!")

# for item in lie:
#     print(item)
# else:
#     print("LOOP IS END !")

# print("\n")

name = ["Junaed", "Atika", "Shorif", "Prianto"]

# for item in name:
#     print(item)
#     for value in item:
#         print(value)
# else:
#     print("NAME IS END !")


'''
'break' is used to come out of the loop when encountered. It instructs the program to – 
exit the loop now.
'''
for item in name:
    if ( item == "bug"):
        break # bug pawa te condition true hoiye jabe LOOP theke veir hoiya jabe ..
    print(item)
else:
    print("NAME IS END !")

print("")


'''
‘continue’ is used to stop the current iteration of the loop and continue with the next 
one. It instructs the Program to “skip this iteration”.
'''
for item in name:
    if ( item == "bug"):
        continue # condition true hoiya te bug iteration bat dia next iteration theke kaj kora shuru korbe
    print(item)
else:
    print("NAME IS END !")

''''
        pass is a null statement in python. 
'''

# for item in name :
#     wihout "pass" function will give error

'''
We need the pass statement because sometimes we don't want to 
execute the loop right now. We want to leave it for later. 
If we only write the syntax and leave it empty, the compiler 
will show an error. That is why we use the "pass" statement 
to avoid getting an error.
'''

for item in name :
    pass # there will be no error 
    #It instructs to “do nothing”.
    # there is nothing going to print 