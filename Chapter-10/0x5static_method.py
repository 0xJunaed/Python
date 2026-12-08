
'''
PROBLEM: normal methods always receive the object automatically.

    junaed.greet() becomes Worker.greet(junaed)

If greet() has no parameter to receive it, we get:
    TypeError: greet() takes 0 positional arguments but 1 was given

Even if the method does not need the object, Python still passes it,
because that is how normal (bound) methods work.

SOLUTION: @staticmethod
A static method does NOT receive the object (or the class) automatically.
Use it when the method does not need any data from the object (self).
'''

# Sometimes we need a function that does not use the self parameter.
# We can define a static method like this:

class Worker:
    # Class attributes (shared by all objects)
    language = "C & python"
    salary = 200000

    @staticmethod  # tells Python: greet() is a static method, no object is passed to it
    def greet():
        print("Hello! Sir")


junaed = Worker()
junaed.name = "Junaed"  # instance attribute (greet() does not use it)

junaed.greet()   # works. Python does NOT pass junaed, so this is the same as Worker.greet()
Worker.greet()   # also works, a static method can be called through the class directly

print(junaed.name)
# Without @staticmethod and without a parameter:
#   def greet(): ...
#   junaed.greet()  -> TypeError: takes 0 positional arguments but 1 was given
#   Worker.greet()  -> works (nothing is passed when called through the class)