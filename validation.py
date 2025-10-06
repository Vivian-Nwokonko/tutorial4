#using conditionals to validate  forms. ie if you are trying to design
# a FORM and you want certain fnctions

username = input("Enter username: ")
password = input ("Enter password: ")

if username and password != " ":
    if username == "theola" and password == "1234":
        print(f"Welcome{username} to your account")
    else:
        print(f"{username} does not eist")
else:
    print(f"Please put in log in details")
    
    
