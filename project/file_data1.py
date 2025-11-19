mcq=[]
# option=[]
# question=[]
# answer=[]


while True:
    print("1.Teacher")
    print("2.Student ")
    print("0.Exit")
    choice=input("please select your designation:")

    if choice=="1":
        print("1.add question")
        print("2.remove question")
        print("3.update question")
        print("4.delete question")
        print("5.display question")
        print("0.exit")
        t_choice=input("enter the choice:")

        if t_choice=="1":
            question=input("enter the question:")
            option_A=input("A.")
            option_B=input("B.")
            option_C=input("C.")
            option_D=input("D.")
            answer=  input("enter the correct answer(A/B/C/D):")
            while answer not in ['A','B','C','D']:
                print("invalid answer , please enter the correct option(A/B/C/D) ")
                answer=  input("enter the correct answer(A/B/C/D):")

                ###for store the question in the mcqs
            mcq.append({"ques":question,
                        "mcqs":[option_A,option_B,option_C,option_D],
                        "ans":answer})
            print("question added successfully")
            print(mcq)


        elif t_choice=="2":
            if not mcq:
                print("No questions available.")
            else:

                print("please enter the question you want to delete:")
                print(mcq)
                # del my_dict['a']
                # print(my_dict)  # {'c': 3}

                # key_to_remove=input("enter the question you want to delete")

                # if key_to_remove in mcq:
                #     del ques[key_to_remove]
                #     print(f"key '{key_to_remove}' removed  successfully ")
                # else:
                #     print(f"key '{key_to_remove}' not found in dictionary")
                # print(mcq)
                question = input("Enter the question to remove: ")
                for q in mcq:
                    if q["ques"] == question:
                        mcq.remove(q)
                        print("Question removed successfully!")
                        break
                    else:
                        print("Question not found!")

        elif t_choice=="3":
            if not mcq:
                print("No questions available.")
            else:
                question=input("enter the question you want to update :")
                for i in mcq:
                    if i["ques"] == question:
                        i["ques"] = input("Enter new question: ")
                        i["mcqs"] = [input("Enter new option A: "), input("Enter new option B: "), input("Enter new option C: "), input("Enter new option D: ")]
                        i["ans"] = input("Enter new correct answer (A/B/C/D): ")
                        while answer not in ['A','B','C','D']:
                            print("invalid answer , please enter the correct option(A/B/C/D) ")
                            answer=  input("enter the correct answer(A/B/C/D):")
                        print(mcq)
        elif t_choice=="5":
            break
    elif choice == "0":
        break
    else:
        
        print("Invalid choice!")
                        

