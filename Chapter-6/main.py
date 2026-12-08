condition = 22
if(condition > 25):
    print("Big")
elif(condition < 30):
    print("Low")
else : 
    print("Error")

print("")
'''
Quick Quiz: Write a program to print yes when the age entered by 
the user is greater than or equal to 18.
'''
print("You will be selected if your age 18+ or 18 ")
age = int(input("Enter Your age : "))

if (age >= 18):
    print("Congrulation ! Your are Selected.")
elif(age < 18):
    print("You are not selected. Sorry !")
else:
    print("Unexpected Error !")

print("")

'''
Advance version !
'''
print("You will be selected if your age 18+ or 18 ")
age = int(input("Enter Your age : "))

if (age >= 18 and age <= 70 ):
    print("Congrulation ! Your are Selected.")
elif(age < 18 and age >= 7):
    print("Your are not selected. Sorry !")
else :
    print("Unexpected Error !")





