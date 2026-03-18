

digits = "1234567890"
def analyze_password(password, min_length = 8,has_digit=True):
    if len(password) < min_length:
        print("Zadane heslo je kratke")

    for i in password:
        if i in digits:
            print("Vytvorili jste heslo")
            break
        else:
            print("Zadane heslo musi obsahovat cislici")

    return password
print(analyze_password("hsghfhsd5"))
