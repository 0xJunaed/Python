'''
                    Write a python program using function to convert Celsius to Fahrenheit. 

                    To convert Celsius to Fahrenheit, we use the C to F formula which is °F = (9/5) °C+32. 
'''


def cel_to_fah(C):
    F = (9/5)*C+32
    return (f"Celsius to Fahrenheit is  : {F}")

C = int(input("Enter Your Celsisu Temperature to conver Fahrenheit : "))


print(cel_to_fah(C))