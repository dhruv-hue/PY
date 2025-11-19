mcq =[]

while True:

    print("1.teacher")
    print("2.student")
    print("0.exit")
    choice=input("enter your designation")

    if choice=="1":

        print("1.add question")
        print("2.remove question")
        print("3.update question")
        print("4.delete question")
        print("5.display question")
        print("6.exit")

        t_choice=input("enter the operation you want to perform ")  

        if t_choice=="1":

            question=input("enter the question:")
            option_a=input("enter the option a:")
            while not option_a.strip():
                print("option_a cannot be empty please enter the -perfect value:")
                option_a=input("enter the option a:")
            option_b=input("enter the option b:")
            while not option_b.strip():
                print("option_b cannot be empty please enter the -perfect value:")
                option_b=input("enter the option b:")
            option_c=input("enter the option c:")
            while not option_c.strip():
                print("option_c cannot be empty please enter the -perfect value:")
                option_c=input("enter the option c:")
            option_d=input("enter the option d:")
            while not option_d.strip():
                print("option_d cannot be empty please enter the -perfect value:")
                option_d=input("enter the option d:")
            answer=input("enter the answer:")
            while not answer.strip():
                print("ans cannot be empty please enter the proper answer!!!")
                answer=input("enter the answer:")
            

            mcq.append({"ques":question,
                        "option":[option_a,option_b,option_c,option_d],
                        "answer":answer
            })
            print(mcq)

        elif t_choice=="2":

            if not  mcq:
                print("no question are availabe :")
            else:
                print(mcq)
                question=input("enter the question to be  remove :")

            for q in mcq:
                if q["ques"]==question:
                    mcq.remove(q)
                    print("question removed succefully")
                    break
                else:
                    print("question not found :")

        elif t_choice=="3":

            if not mcq:
                print("no question available!!!")
            else:
                question=input("enter the question you want to update!!!?")

                for i in mcq:
                    if i["ques"]==question:
                        i["ques"]=input("enter the new question:")
                        i["option"]=[input("enter the option(A):"),
                                     input("enter the option(B):"),
                                     input("enter the option(C):"),
                                     input("enter the option(D):"),]
                        i["answer"]=input("enter the correct answer:")
                        while i["answer"] not in ['A','B','C','D']:
                            print("invalid answer," \
                            " please enter the correct option out of (A,B,C,D):")
                            i["answer"]=input("enter the correct answer:")
                            print(mcq)

        elif t_choice=="5" :
            print(f"here are the list of quesrtion :{mcq}")   
        elif t_choice=="0":
            break
        else:
            print("invalid choice")

    elif choice=="2":    
        if not mcq:
            print("there is not any question:")
        else:
            score = 0
            wrong_question=[]
            for q in mcq:
                print(q['ques'])
                print(f"option A:{q['option'][0]}")
                print(f"option B:{q['option'][1]}")
                print(f"option C:{q['option'][2]}")
                print(f"option D:{q['option'][3]}")
                answer=input("enter your answer(A/B/C/D):")

                while answer not in  ['A','B','C','D']:

                    print("please enter the (A/B/C/D):")
                    answer=input("enter your correct answer:")
                if answer==q['answer' ]:
                    score+=1
                else:
                    wrong_question.append({"question": q['ques'], "correct_answer": q['answer']})
                    
            print(f"your final score is:{score} out of {len(mcq)}") 
            if wrong_question:  
                print("You got the following questions wrong:")
                for i, question in enumerate(wrong_question, start=1):
                    print(f"{i}. {question['question']}")
                    print(f"Correct answer: {question['correct_answer']}")
 
    elif choice == "0":
        break

    else:
        print("Invalid choice!")
        