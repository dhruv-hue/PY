teacher=[]
student=[]
question=[]
list = [["abc@gmail.com","1@123"],["xyc@gmail.com","2@13"],["wfd@gmail.com","3@123"],["xyz@gmail.com","4@123"],["gml@gmail.com","5@123"]]

while True:
    decision=input("please select your occupation: 1 .Teacher 2.student 3.Exit")
    
    if decision=="1":

        print("please select the option below :1 :login  2:register 0:exit")
        choice=input("enter your choice:")

        if choice=="1":

            print("Login data")

            email=input("enter the email id :")
            password=input("enter the password ")

            if [email,password] in list :
                print("login successfully")
            else: 
                print("invalid data")


        # print(list)
        ####register data

        elif choice=="2": 
            email=input("enter the email id :")
            password=input("enter the password ")

            list.append([email,password])
            print(list)
        else:
            print("thank you for visiting us ")
            break
    elif decision =="2":
        print("please select the option below :1 :login  2:register 0:exit")
        choice=input("enter your choice:")
        if choice=="1":

            print("Login data")

            email=input("enter the email id :")
            password=input("enter the password ")

            if [email,password] in list :
                print("login successfully")
            else: 
                print("invalid data")


        # print(list)
        ####register data

        elif choice=="2": 
            email=input("enter the email id :")
            password=input("enter the password ")

            list.append([email,password])
            print(list)
        else:
            print("thank you for visiting us ")
            break
    else:
        print("you enter exit ")

   