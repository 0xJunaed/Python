

#                                       OOP Pillar 3. Inheritance:


'''
Inheritance is a way of creating a new class from an existing class.

The existing class is called the Parent/Base class, and the new class is
called the Child/Derived class.

The child class can use the attributes and methods of the parent class
without writing them again. This helps us avoid code duplication and
makes our code easier to maintain.

The child class can also add new attributes and methods or override
existing ones whenever needed.
'''


class Employee:  # We call this the Parent/Base class
    company = "Mega IT"

    def show(self):
        print(f"The name is {self.name} and the salary is {self.salary}")


# We can use the attributes and methods of the 'Employee' class
# through objects of the 'Programmer' class.

# Without inheritance, we would have to write the same attributes and
# methods again inside the 'Programmer' class.
# For example, we would need to copy the 'company' attribute and the
# 'show()' method from 'Employee' into 'Programmer'.
#
# Copying many methods is difficult and makes the code harder to maintain.
# If we need to change something, we may have to update it in multiple places.
#
# Instead of copying everything, we can inherit the 'Employee' class
# into the 'Programmer' class and reuse its attributes and methods.


class Programmer(Employee):  # 'Programmer' inherits from 'Employee'

    # Everything available through inheritance from 'Employee' can also
    # be accessed through a 'Programmer' object, unless overridden.

    company = "Mega Infotech-IT"  # We override the inherited class attribute

    def showlanguage(self):
        # This method is added to 'Programmer'.
        # It is not defined in 'Employee', but it is available to
        # 'Programmer' objects.
        print(f"The name is {self.name} and he is good with {self.language} language")


a = Employee()
b = Programmer()

print(a.company, b.company)