#
def min_len(password):
    if len(password)>= 8:
        return True
    return False
#
def digit(password):
    for char in password:
        if char.isdigit():
            return True
    return False
#
def upper(password):
    for char in password:
        if char.isupper():
            return True
    return False

def check_password(password):
    password = password.strip()
    if password == "":
        return False, "Pasword is empty"
    if not min_len(password):
        return False, "Password is to short"
    if not digit(password):
        return False, "Pasword dosn`t have digit"
    if not upper(password):
        return False, "Password doesn`t have big letter"
    return True, " "

password = input("Enter password ")
strong, reason = check_password(password)
if strong:
    print("Password is strong")
else:
    print("Password is not strong:")
    print("\t", reason)
