'''Write a program to create a dictionary of 
    bangla words with values as their English 
translation. Provide user with an option to look it up! '''


translation = {"ami":"Me", "tumi":"You", "ken":"Why", "khabar":"Food",
                "kalo":"Black", "baro":12,  }

print(translation.keys(),"\n")

take = input("Which English word You need to translate ?  : ")
print(translation.get(take))

# we can print without using ".get" function

print(translation[take]) # Easy way just you have to use your brain you bitchh..