registered_users = []     
#for user registration
def register():
    username = input("Enter your username: ")
    password = input("Enter your password: ")
    confirm_password = input("Confirm your password: ")
    if password == confirm_password:
        registered_users.append({"username": username, "password": password})
        # open(f"{username}.txt",'x')
        # open(f"{username}",'w')
        f=open(username,'w')
        f.write(f'email id:{username}\n')

        print("Registration successful!")
    else:
        print("Passwords do not match. Please try again.")
#for user login 
def login():
    username = input("Enter your username: ")
    password = input("Enter your password: ")
    for i in registered_users:
        if i["username"] == username and i["password"] == password:
            print("Login successful!")
            break
        print("Invalid username or password")



while True:
    print("1. Register")
    print("2. Login")
    print("0. Exit")
    choice = input("Enter your choice: ")

    if choice == "1":
        register()
    elif choice == "2":
        login()
        
    elif choice == "0":
        break

    else:
        print("Invalid choice")

    print("\n Registered Users:")
    for i in registered_users:
        print("Username:", i["username"])


# f=open(username,'w')
# f.write(f'email id:{username}\n')
# f.close()