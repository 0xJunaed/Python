'''
Write a program which finds out whether a given name is present in a list or not.

'''

namelist = ["Junaed", "Atika", "Alo", "Ariyan", "Shorif", "sadia", "Rohan"]

name = input("Enter Your  Name Plz : ")


if (name in namelist):
    print("Congratulation Your Name On The List !")
else:
    print("SORRY! You Are Fail..")