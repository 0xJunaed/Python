''''
                    Write a python function which converts inches to cms.

                    To convert inches to the centimeter values, multiply the given inch value by 2.54 cm. 
'''




def Inch_to_Cen(in_value):
    Cen_value = (inch_value*2.54)
    return Cen_value

inch_value = int(input("Enter your inches value's : "))
print(f"Inches to centimeter values is : {Inch_to_Cen(inch_value)}")


'''
            Now advance verison 
                Inches to Centimeter and Centimeter to Inches
'''


def in_to_cms(inh):
    cms = inh*2.54
    return cms

def cms_to_in(cms):
    inh = cms/2.54
    return inh

print("To calculate Inches to Centimeter press 1. \nTo calculate Centimeter to Inches press 2. ")
value = int(input())

print("")

if ( value == 1):
    inh = int(input("Enter Inches to convert Centimeter : "))
    print(f"Inches to centimeter is : {in_to_cms(inh)}")

elif( value == 2):
    cms = int(input("Enter Centimeter to convert Inches : "))
    print(f"Centimeter to Inches is : {cms_to_in(cms)}")
else:
    print("WRONG Value Interpeted !! ")

    