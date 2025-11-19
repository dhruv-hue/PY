user_data=[{"email":"abc@123","pass":"123"},
            {"email":"abc@456","pass":"456"},
             {"email":"abc@789","pass":"789"}]

email =input("enter the email:")
password = input("enter the password:")

# {user_data.append(email),
# user_data.append(password)}

print(user_data)

if {"email":email,"pass":password} in user_data :
    print("login successfully")
else: 
    print("invalid data")
