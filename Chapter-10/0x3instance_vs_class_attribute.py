class Worker:
    # Class attributes (shared by all objects, used as defaults)
    language = "C & python"
    salary = 200000


junaed = Worker()
junaed.name = "Junaed"  # instance attribute

junaed.language = "JavaScript"  # Guess the output: "C & python" or "JavaScript"?

# If we comment out the line above, what will be printed? "C & python".

# When we access junaed.language, Python first checks whether the OBJECT (junaed)
# has an instance attribute with that name.
#   - If yes, it uses the instance attribute.
#   - If not, it falls back to the class attribute.

# Assigning through an object (junaed.language = ...) creates an instance
# attribute on that object only. It does NOT change the class attribute,
# because it affects only that particular object (junaed).

# So instance attributes take preference over class attributes when we access them.
print(junaed.name, junaed.language, junaed.salary)
# Output: Junaed JavaScript 200000
# (salary is not set on junaed, so Python uses the class attribute)

# Think of Worker() as a blank form. If we make changes to one copy of the form,
# the original form