# Login page of Project

print("Welcome to the login Page")

username = input("Enter the username:")
password = input("Enter the password:")

# Ckheck if the username and password are correct
if username == "admin" and password == "password":
    print("Login successfully")
else:
    print("Login Failed")