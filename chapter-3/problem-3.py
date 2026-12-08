
#In String if you want to access value then 
# you have to do by index number 
# String index start from '0-n'

string = "Hello World   what are you guys doing   "
#         ...........   ....
#'   ' 3 space was detected on the value of index : 11 ( starting of space)
print(string.find("   "))

print(string.find("d")) # 10 position, 11th was space start

# There was no 3 space that's why there -1 showed if we try 
# to find something that's not available will  always '-1'
string = "Hello World what are you guys doing "

print(string.find("   "))

string = "Hello World what are you guys doing "

print(string.find("H"))

string = "Hello World what are you guys doing "

print(string.find("W"))



