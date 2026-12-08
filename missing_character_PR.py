
def missingCharacters(s):
    datas = set(s)
    result = ""
    string_number = "0123456789abcdefghijklmnopqrstuvwxyz"
    for data in string_number : 
        if data not in datas :
            result += data
    return result


print(missingCharacters("8hypotheticall024y6wxz"))


