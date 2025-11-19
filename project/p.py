# bash
# pip install pwinput
import pwinput

registered_data=[]

while True:
    print("1.Register")
    print("2.login")
    print("0.Exit")
    choice=input("enter your choice :")

    if choice=="1":
        username=input("enter the username:")
# - At least 8 characters long
# - At least one lowercase letter
# - At least one uppercase letter
# - At least one digit
# - At least one special character

        password=pwinput.pwinput("enter the password:")
        confirm_password=pwinput.pwinput("Re-enter the password:")
        if password != confirm_password:
            print("password doesn't match please enter correct details")
            continue

            has_uc=False
            has_lc=False
            has_digit=False
            has_sc=False

            for i in password:
                if i >= 'A' and i<='Z':
                    has_uc=True
                elif i>='a' and i<='z':
                    has_lc= True  
                elif i>='0' and i<='9':
                    has_digit=True
                elif i in "!@#$%^&*()_+-={}:<>?,./":
                    has_sc=True

            if len(password)>= 8 and has_digit and has_lc and has_sc and has_uc:
                print("registration successfull!!!")
                registered_data.append({"user":username,"pass":password})
            else:
                print("password doesn't match the requirement pleasse check the following ")
                if not has_digit:
                    print("password doesn't have any digit ")
                if not has_lc:
                    print("password doesn't have lower case ")
                if not has_sc:
                    print("passwoerd doesn't have speacial character ")
                if not has_uc:
                    print("password doesn't have any upper case ")
                if len(password)<8:
                    print("password is less than 8 character ")

            

    elif choice=="2":
        user1=input("enter the username:")
        pass1=pwinput.pwinput("enter the password:")
        for i in registered_data:
            if i["user"] == user1 and i["pass"]==pass1:
                print("login successfull")
                break
            else:
                print("invalid username and password")

    elif choice == "0":
        break

    else :
        print("invalid choice ")

    print("registered user:")
    for i in  registered_data:
        print("username",i["user"])
