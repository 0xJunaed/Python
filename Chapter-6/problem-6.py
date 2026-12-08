'''
Write a program to calculate the grade of a student from his marks from the 
following scheme: 
90-100 => Ex 
80-90 => A 
70-80 => B 
60-70  =>C 
50-60 => D 
<50        
=> F 
'''
mark = int(input("Enter your subject mark : "))

if (mark <= 100 and mark >=90):
    print("Your Grade Is Ex")
elif (mark <= 89 and mark >=80):
    print("Your Grade Is A")
elif (mark <= 79 and mark >=70):
    print("Your Grade Is B")
elif (mark <= 69 and mark >=60):
    print("Your Grade Is C")
elif (mark <= 59 and mark >=50):
    print("Your Grade Is D")
else:
    print("Your Are Fail BOOO : F ####")
