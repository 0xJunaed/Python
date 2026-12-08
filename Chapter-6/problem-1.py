'''
        Write a program to find the greatest of four numbers 
        entered by the user. 
'''

print("A progream to find greatest of four numbers entered by the users ..")



user1 = int(input("Enter the 1t number : "))
user2 = int(input("Enter the 2nd number : ")) 
user3 = int(input("Enter the 3rd number : ")) 
user4 = int(input("Enter the 4th number : "))  
if (user1 > user2 and user1 > user3 and user1 > user4) :      
    print(f"1st number is the greatest : {user1}") 
elif (user2 > user1 and user2 > user3 and user2 > user4) :      
    print(f"2nd number is the greatest : {user2}") 
elif (user3 > user1 and user3 > user2 and user3 > user4) :      
    print(f"3rd number is the greatest : {user3}") 
else :     
    print(f"4th number is the greatest : {user4}")

print("")


'''
Now Advance verison !!
'''

userlist = []

user1 = int(input("Enter the 1t number : "))
userlist.append(user1)
user2 = int(input("Enter the 2nd number : "))
userlist.append(user2)
user3 = int(input("Enter the 3rd number : "))
userlist.append(user3)
user4 = int(input("Enter the 4th number : "))
userlist.append(user4)

print(type(userlist))
print(len(userlist))
userlist.sort()
print(f"Bigest Number is : {userlist[3]}") 
# are you asking why 3 index is given ? 
# Just think your self you would find the result !
print(userlist)

# more advance 

numbers = [int(x) for x in input("Enter number: ").split()] # but have to give number continuesly mean on same input
numbers.sort()
print(f"Bigest Number is : {numbers[3]}")