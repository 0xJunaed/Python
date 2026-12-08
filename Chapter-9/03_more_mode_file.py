# file = open("MultiLine.txt")
file = open("Chapter-9/MultiLine.txt")

# text = file.readline()
# # .read() function kono file direct full read kore dito 
# # readline() kono file er first single ta read kore dibe
# # aslo readline() print or save line or any text as a 'string'

# text2 = file.readlines()
# # readlines() kono file er shob gula line list rupe read kore dibe 

# # So the difference between readline() & readlines() is that
# # readline() just print the first single line of a file 
# # readlines() print all the line in a file as a 'list'


# print(text)
# print(text2, type(text2)) # readlines() print all the line as a list so type will be aslo  'list'

# comment all the uper code before using this code bcz for readlines our curser will go at the
# end how many time try we will not get the value 

line1 = file.readline() 
print(line1)
# '''
# one problem i faced that you can't print any file if you initialised this file any other veriable ex : # text2 = file.readlines()
# without comment this statment if you try to print these code then you will face not an a error but there nothing will be print without
# the type of veriable (str)
# also same thing goes to this statement # text = file.readline() if this statement are uncomment then you not going to able print/see the first line 
# '''
line2 = file.readline()
print(line2, type(line2))

line3 = file.readline()
print(line3, type(line3))

line4 = file.readline()
print(line4, type(line4))

# # what will be happend if we print another line ? in "multi_line.txt" remember there are '4' line in multi_line.txt 
# # does we will se any error? or not ?
# not we are not going to see any error our curser right know at the end so there are no more line that readline() gonna print 
# ex : 'empty' 
print("")
line5 = file.readline()
print(line5, type(line5)) # there will be print a empty and the type of line5 ='string'

'''
same work using while loop 
# '''
# line = file.readline()
# while(line != ""): # when line == "" // empty true then condition will be false and getout from the while loop!
#     print(line)
#     line = file.readline()

# file.close()
# import os
# print(os.getcwd())  # Shows the current directory