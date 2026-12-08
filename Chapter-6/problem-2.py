'''
Write a program to find out whether a student has passed or failed if it requires a 
total of 40% and at least 33% in each subject to pass. Assume 3 subjects and 
take marks as an input from the user. 

'''
# taking 3 sub. number from the user 
sub1 = int(input("Enter Your first Sub. Number : "))
sub2 = int(input("Enter Your second Sub. Number : "))
sub3 = int(input("Enter Your third Sub. Number : "))

# calculating sum of 3 sub. numbers
totalmark = 100*(sub1+sub2+sub3)/300
print("")

if (totalmark > 40 and sub1 >= 33 and sub2 >= 33 and sub3 >= 33 ):
    print("Congratulation!,Your Are Pass")
    print(f"Your Total Mark is {totalmark}")
else:
    print("You are fail bitch.. try again next year motherfucker!!")
