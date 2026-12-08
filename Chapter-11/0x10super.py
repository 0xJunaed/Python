'''
super() is used to access methods of a parent class from a child class.

Sometimes, we want to execute the constructors of the parent classes
along with the constructor of the child class.

For example, when we create a 'Manager' object, we may want the
constructors of 'Manager', 'Programmer', and 'Employee' to run.

To do this, we use super().

Syntax:
super().method_name()

If we want to call the parent constructor, we write:
super().__init__()

Remember:
super() does not automatically call every parent constructor.
Each constructor must call super().__init__() to continue the chain.
'''


# class Employee:
#     def __init__(self):
#         print("Constructor of Employee")
#     a = 1
#
# class Programmer(Employee):
#     def __init__(self):
#         print("Constructor of Programmer")
#     b = 2
#
# class Manager(Programmer):
#     def __init__(self):
#         print("Constructor of Manager")
#     c = 3
#
#
# o = Employee()
# print(o.a)
#
# o = Programmer()
# print(o.b, o.a)
# # Here, only the Programmer constructor runs.
# # Although Programmer inherits from Employee, its own __init__()
# # does not automatically call Employee's __init__().
#
# o = Manager()
# print(o.c, o.a, o.b)
# # Similarly, only the Manager constructor runs.
# # Its __init__() does not automatically call the parent constructors.


'''
Sometimes, we want the parent constructors to run along with the
child constructor.

For example, when the Manager constructor runs, we also want the
Programmer and Employee constructors to run.

We can use super().__init__() to achieve this.

In the Manager class, super().__init__() calls the next __init__()
method in the inheritance chain, which belongs to Programmer.

Then, Programmer's super().__init__() calls Employee's __init__().

After Employee's constructor finishes, execution returns to Programmer,
then returns to Manager.

We can also use super().method_name() to call other methods defined
in the inheritance chain, not just constructors.
'''


class Employee:
    def __init__(self):
        print("Constructor of Employee")

    a = 1


class Programmer(Employee):
    def __init__(self):
        super().__init__()  # Calls Employee's constructor
        print("Constructor of Programmer")

    b = 2


class Manager(Programmer):
    def __init__(self):
        super().__init__()  # Calls Programmer's constructor,
                            # which then calls Employee's constructor
        print("Constructor of Manager")

    c = 3


o = Manager()
print(o.c, o.a, o.b)