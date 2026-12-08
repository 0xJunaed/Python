'''
        While LOOP !!
'''

'''
Quick Quiz: Write a program to print 1 to 50 using a while loop.
'''
quiz = 1

while(quiz < 51): # (n-1) that's why 51-1 = 50
    print(quiz)
    quiz += 1 #Important thing that there are no increament oprerator like other languages .(++)
print("END")


''' 
Quick Quiz:  Write a program to print the content of a list using while loops. 
'''
print("List : ")

li = [20, 50, 60, 60.6, 77, "Junaed"]

#lie = len(li) don't need to writre extra line's we can do this thing in one line 
i = 0
#while(i < lie):
while(i < len(li)):  #example , if the len = 7 then it going to count 6 after that loops will break
    # but how does it printing all the element do you know ? I hop you know very well !
    print(li[i])
    i += 1
print("")


