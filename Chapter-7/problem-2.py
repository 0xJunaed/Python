'''
Write a program to greet all the person names stored in a list 'l' and which starts 
with S. 
l = ["Harry", "Soham", "Sachin", "Rahul"] 
'''

namelist = ["Junaed", "Rayven", "Sohan", "Kazzi"]

for name in namelist:
    if (name.startswith("S")):
        print(f"Hello, Chutiyas {name}")
else:
    print("That's all")
