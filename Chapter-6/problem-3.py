'''
A spam comment is defined as a text containing following keywords: 
“Make a lot of money”, “buy now”, “subscribe this”, “click this”. Write a program 
to detect these spams.

'''
file1 = "Make a lot of money"
file2 = "buy now"
file3 = "subscribe this"
file4 = "click this"


message = input("Enter your comment : ")

if ((file1 in message) or (file2 in message) or (file3 in message) or (file4 in message)) :
    print("This comment detected as a Spam comment !")
else:
    print("This comment not detected as a Spam comment !")


# More better way 

spam_commentWord = ["Make a lot of money", "buy now", "subscribe this", "click this"]
message = input("Enter your comment : ")
if message in spam_commentWord :
        print("This comment detected as a Spam comment !")
else:
    print("This comment not detected as a Spam comment !")
