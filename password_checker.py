password = input("Please enter an password")
length = len(password)
special_chars = "!@#$%^&*()"
found_special = False

#Weak
if length < 8:
    print ("Weak password.")

#Special Characters Check
for chars in special_chars:
    if chars in password:
        found_special = True
        break

#Numbers check
def has_numbers(password):
    has_number = any(char.isdigit() for char in password)
    return (has_number)

#Upper case check
def has_uppers(password):
    has_upper = any(char.isupper() for char in password)
    return (has_upper)

has_number = has_numbers(password)
has_upper = has_uppers(password)

if length >= 8 and(not found_special or not has_number or not has_upper):
    print ("Medium strength password")

elif length >=8 and found_special and has_number and has_upper:
    print ("Strong password")
