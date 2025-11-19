# Initial user data
users = [
    ["abc@gmail.com", "1@123"],
    ["xyc@gmail.com", "2@13"],
    ["wfd@gmail.com", "3@123"],
    ["xyz@gmail.com", "4@123"],
    ["gml@gmail.com", "5@123"]
]

print("==== Welcome to User System ====")
print("Choose an option:")
print("1. Login")
print("2. Register")

choice = input("Enter 1 for Login or 2 for Register: ").strip()

if choice == "1":
    print("\n Login Section")
    email = input("Enter your email: ").strip()
    password = input("Enter your password: ").strip()

    if [email, password] in users:
        print(" Login successful!")
    else:
        print(" Invalid email or password.")

elif choice == "2":
    print("\n Registration Section")
    new_email = input("Enter new email: ").strip()
    new_password = input("Enter new password: ").strip()

    existing_emails = [user[0] for user in users]
    if new_email in existing_emails:
        print(" Email already registered. Please login instead.")
    else:
        users.append([new_email, new_password])
        print(" Registration successful!")

else:
    print(" Invalid choice. Please enter 1 or 2.")

# Show updated users list (for testing/demo only)
print("\n Updated Users List:")
for user in users:
    print(user)
