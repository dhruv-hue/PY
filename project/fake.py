
# registered_users = {}  # Create an empty dictionary
# username = "john"
# password = "hello123"
# registered_users[username] = password  # Assign the password to the username key
# print(registered_users)  # Output: {'john': 'hello123'}


registered_users = {}

def register():
    username = input("Enter your username: ")
    password = input("Enter your password: ")
    confirm_password = input("Confirm your password: ")
    if password == confirm_password:
        registered_users[username] = password
        f = open('users.txt', 'a')
        f.write(f"{username},{password}\n")
        f.close()
        f = open(username, 'w')
        f.write(f'email id:{username}\n')
        f.close()
        print("Registration successful!")
    else:
        print("Passwords do not match. Please try again.")

def login():
    username = input("Enter your username: ")
    password = input("Enter your password: ")
    if username in registered_users and registered_users[username] == password:
        print("Login successful!")
    else:
        print("Invalid username or password")

try:
    f = open('users.txt', 'r')
    for line in f:
        username, password = line.strip().split(',')
        registered_users[username] = password
    f.close()
except FileNotFoundError:
    pass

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
    for username in registered_users:
        print("Username:", username)