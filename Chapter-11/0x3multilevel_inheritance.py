class Employee : 
    a = 1

class Programmer(Employee):
    b = 2

class Manger(Programmer):
    c = 3


main = Employee()
print(main.a) # print the a attribute
# print(main.b) # we will get error because 'b' attribute are not available on the 'Employee' class

main2 = Programmer()
print(main2.a, main2.b) # print the a, b attribute
# print(main2.a, main2.b, main2.c) # but c attribute are not availablle so we will get error

main3 = Manger()
print(main3.a, main3.b, main3.c)