list = [["abc@gmail.com","1@123"],["xyc@gmail.com","2@13"],["wfd@gmail.com","3@123"],["xyz@gmail.com","4@123"],["gml@gmail.com","5@123"]]

print("Login data")

email=input("enter the email id :")
password=input("enter the password ")

if [email,password] in list :
    print("login successfully")
else: 
    print("invalid data")


# print(list)
####register data


email=input("enter the email id :")
password=input("enter the password ")

list.append([email,password])
print(list)