'''
Encapsulation means keeping data and the methods that work with that data
together inside a class. It also helps control how the data is accessed
or modified from outside the class.

Here, we have defined the 'Mobile' class with attributes like name,
model, and IMEI.

We use double underscores (__) before an attribute name to make it
private-like. This helps prevent direct access to that attribute from
outside the class using its original name.

To access or modify these attributes in a controlled way, we can use
methods called getters and setters.
'''


# Design
class Mobile:
    def __init__(self, name, model, imei):
        self.__name = name
        self.__model = model
        self.__imei = imei  # Private-like attributes

    def charge(self):
        print("Phone is charging")

    # Getter method:
    # We use this method to get the value of the private-like IMEI attribute.
    def imei_getter(self):
        return self.__imei

    # Getter method:
    # We use this method to get the value of the private-like name attribute.
    def name_getter(self):
        return self.__name

    # Setter method:
    # We use this method to change the value of the name attribute.
    def name_setter(self, name):
        self.__name = name


# Outside world (user)

# Registration: creating a Mobile object
iphone = Mobile("Phone", "17", "1xkaf1")

# Getting the name using the getter method
print(iphone.name_getter())

# Changing the name using the setter method
iphone.name_setter("NIGGA")

# Getting the updated name
print(iphone.name_getter())