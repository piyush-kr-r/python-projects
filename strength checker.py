
password = input("Enter your password: ")
def is_count(password):
    if len(password)>=8:
        return True
    else:
        return False

def check_number(password):
    for char in password:
        if char.isdigit():
            return True
    
    return False

def check_upper(password):
    for u in password:
        if u.isupper():
            return True
    
    return False
        
def check_special(password):
    special=',.?"/!@#$%^&*'
    for s in password:
        if s in special:
            return True 
    
    return False
        
count=is_count(password)
num=check_number(password)
special=check_special(password)
up=check_upper(password)

if count == False:
    print("- Password is too short (need at least 8 characters)")
if num == False:
    print("- No number found (add at least one digit)")
if up == False:
    print("- No uppercase letter found")
if special == False:
    print("- No special character found")

if count==True and num==True and special==True and up == True:
    print("password status: strong")
elif count==True and num==True and special == True and up==False:
    print("password status: moderate")
elif count==True  and num == True and up==False and special ==False:
    print("password status: weak")
elif count ==True and num==False and special==False and up==False:
    print("password status: very weak")

else:
    print("password too short: try again")
 
