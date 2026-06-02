'''Custom Password Validator
 Input a password.
 Check:
o Minimum length
o Contains uppercase, lowercase, digit, special character
o No spaces
o Not among common weak passwords'''
pswrd=input("Enter the password from user")
common_pswrd=["password","12345678","qwertyuiop"]
def password_validator(pswrd):
    if len(pswrd)<8:
        print("password should be atleast 8 characters long")
        return False
    
    for char in pswrd:
        if 'A'<=char<='Z':
            return True
        elif 'a'<=char<='z':
            return True
        elif '0'<=char<='9':
            return True
        elif char in "!@#$%^&*()_=+/*-{}[]\\;:!=\"?|~":
            return True
        elif char==' ':
            print("password should not contain spaces")
            return False
    if pswrd in common_pswrd:
         print("password should not be among common weak passwords")
         return False
    return True

print(password_validator(pswrd))   
        
          