'''Write a program to accept marks of 6 students
 and display them in sorted manner '''

#list are mutable that mean if you want you can change the value inside of "list"

# select the word, right click , select 'change all Occurrences'
#  to change all simmilar word at once

marks = []

mark1 = int(input("Enter The Mark Of 1st student: "))
marks.append(mark1)
mark2 = int(input("Enter The Mark Of 2nd student: "))
marks.append(mark2)
mark3 = int(input("Enter The Mark Of 3rd student: "))
marks.append(mark3)
mark4 = int(input("Enter The Mark Of 4th student: "))
marks.append(mark4)
mark5 = int(input("Enter The Mark Of 5th student: "))
marks.append(mark5)
mark6 = int(input("Enter The Mark Of 6th student: "))
marks.append(mark6)

'''
don't make this mistake by trying to store 'sort'value 
another veriable .. 
'sorts = marks.sort()' is not possible. ..also you can't dirtect 
print the sort value using 'print' "print(marks.sort())" not possible
because list method not return data rather then they directly
change on the source ! 

'''
marks.sort()
print(marks)

print(sorted(marks)) # this is the another we can do sort rather then
# using python method we are using there fucntion for same work case



marks[5] = 55
print(marks)
print('''\ninteresting that the 6th number value you entered are't changed ?
                WHY !?
       bcz on the main time the  "LIST" are shorted and changed the positon between them.
      like the sort values comes first and high value goes on the last postion \n''')
