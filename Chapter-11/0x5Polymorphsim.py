

#                                       OOP Pillar 4. Polymorphism:

'''
A function that can take many forms.

• Polymorphism literally means "many forms" (from Greek poly = many, morph = form).


Polymorphism means "many forms". In OOP, it means the same method name
can behave differently depending on which object is using it.

Here, all classes have a method named 'capture()', but each class
performs the task differently.

The 'Camera' class has its own 'capture()' method, and the child classes
'Smart_Phone', 'DSLR', and 'Drone' override that method to provide
their own versions.

This is called method overriding, and it is one way to achieve
polymorphism in Python.
'''


class Camera:
    def __init__(self, name):
        self.name = name

    # This is the original capture() method of the parent class.
    def capture(self):
        print("a photo is captured")


class Smart_Phone(Camera):
    def __init__(self, name, resolution):
        super().__init__(name)
        self.resolution = resolution

    # Method overriding:
    # We are redefining the parent's capture() method in this child class.
    # Now, when a Smart_Phone object calls capture(), this version runs.
    def capture(self):
        print("Photo is captured by a Phone")


class DSLR(Camera):
    def __init__(self, name, resolution):
        super().__init__(name)
        self.resolution = resolution

    # We are overriding capture() again, but with different behavior.
    # When a DSLR object calls capture(), this version runs.
    def capture(self):
        print("Photo is captured by DSLR")


class Drone(Camera):
    def __init__(self, name, resolution):
        super().__init__(name)
        self.resolution = resolution

    # Here, capture() behaves differently for a Drone object.
    # The same method name produces a different result.
    def capture(self):
        print("Photo is captured by Drone")


phone = Smart_Phone("Phone", 30)
dslr = DSLR("DSLR", 200)
drone = Drone("Drone", 150)


# Polymorphism in action:
# We call the same method, capture(), on different objects.
# Python runs the version that belongs to each object's class.

phone.capture()
dslr.capture()
drone.capture()