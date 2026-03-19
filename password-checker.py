password = input("Please Enter your Password Here: ")

#length check
length = len(password)

if length < 8:
    print("Length: short")
elif length < 12:
    print("Length: Medium")
else:
    print("Length: Long")

#captial letter check
if any(char.isupper() for char in password):
    print("Has capital letter")
else:
    print("Does NOT have capital letter")

#number check
if any(char.isdigit() for char in password):
    print("Has a number")
else:
    print("Does NOT have a number")

#REQUIREMENTS
long_enough = length >= 8 
has_number = any(char.isdigit() for char in password)
has_capital = any(char.isupper() for char in password)

#FINAL CHECK
if long_enough and has_number and has_capital:
    print("Valid password")
else:
    print("Invalid password")