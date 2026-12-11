# Set a password . Use a while loop to keep asking the user for the password until they get it right.
# Print Access Granted when they enter the correct password.
correct_password = "python123"
while True :
    password = input("enter the Password: ")
    if password == correct_password:
        print("Access Granted")
        break
    else:
        print("Incorrect password, try again: ")

    