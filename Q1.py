# Q1 - Username Validation System

username = input("Enter your username: ")

if username.strip() == "":
    print("Invalid Username: Username cannot contain only spaces.")

elif len(username) < 5:
    print("Invalid Username: Must contain at least 5 characters.")

elif username.lower() == "admin":
    print("Invalid Username: 'admin' is a reserved username.")

else:
    print("Username accepted! Your username is valid.")