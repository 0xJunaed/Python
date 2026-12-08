'''
Write a program to print multiplication table of n using for loops in reversed 
order. 
'''
n = int(input("Enter number : "))

'''
            Solving with For Loop !!
'''

for i in range(10, 1):
    print(i)












# # for i in range(10, 0, -1):
# #     print(f"{n} X {i} = {n * i}")

# # print("")

# # Different way to solve this problem !

# for i in range(1, 11): # n-1 // 10-1 = 9 that's why we take // 11-1 = 10
#     print(f"{n} X {11-i} = {n * (11-i)}")

# print("")

# '''
# 1 10 = 11
# 2 9 = 11
# 3 8 = 11        we take this formula to calculate // orginal formula is n+1-1 = 10+1-1 = 10 
# 4 7 = 11
# 5 6 = 11
# 6 5 = 11
# ..
# .. 
# ..
# ..


# '''

# '''
#         Solving with While Loop !
# '''
# i = 10
# while( i >= 1):
#     print(f"{n} X {i} = {n * i}")
#     i -= 1