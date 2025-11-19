

questions=[]

teachers = []
students = []
#FOR USER SELECTION TEACHER OR STUDENT 
while True:
    print("1. Teacher")
    print("2. Student")
    print("0. Exit")
    choice = input("Enter your choice: ")
# IF TEACHER THEN...
    if choice == "1":
        # from login import *
        print("1. Add question")
        print("2. Remove question")
        print("3. Update question")
        print("4. Display question")
        print("5. Delete question")
        print("0. Exit")
        teacher_choice = input("Enter your choice: ")

        if teacher_choice == "1":
            question = input("Enter the question: ")
            option_a = input("Enter option A: ")
            option_b = input("Enter option B: ")
            option_c = input("Enter option C: ")
            option_d = input("Enter option D: ")
            answer = input("Enter the correct answer (A/B/C/D): ")
            while answer.upper() not in ['A', 'B', 'C', 'D']:
                print("Invalid answer. Please enter A, B, C or D.")
                answer = input("Enter the correct answer (A/B/C/D): ")
            questions.append({"question": question, "options": [option_a, option_b, option_c, option_d], "answer": answer.upper()})
            print("Question added successfully!")

        elif teacher_choice == "2":
            if not questions:
                print("No questions available.")
            else:
                question = input("Enter the question to remove: ")
                for q in questions:
                    if q["question"] == question:
                        questions.remove(q)
                        print("Question removed successfully!")
                        break
                else:
                    print("Question not found!")

        elif teacher_choice == "3":
            if not questions:
                print("No questions available.")
            else:
                question = input("Enter the question to update: ")
                for q in questions:
                    if q["question"] == question:
                        q["question"] = input("Enter new question: ")
                        q["options"] = [input("Enter new option A: "), input("Enter new option B: "), input("Enter new option C: "), input("Enter new option D: ")]
                        q["answer"] = input("Enter new correct answer (A/B/C/D): ")
                        while q["answer"].upper() not in ['A', 'B', 'C', 'D']:
                            print("Invalid answer. Please enter A, B, C or D.")
                            q["answer"] = input("Enter new correct answer (A/B/C/D): ")
                        q["answer"] = q["answer"].upper()
                        print("Question updated successfully!")
                        break
                else:
                    print("Question not found!")

        elif teacher_choice == "4":
            if not questions:
                print("No questions available.")
            else:
                for q in questions:
                    print(q["question"])
                    print("A:", q["options"][0])
                    print("B:", q["options"][1])
                    print("C:", q["options"][2])
                    print("D:", q["options"][3])
                    print("Correct answer:", q["answer"])

        elif teacher_choice == "5":
            questions.clear()
            print("All questions deleted!")

        elif teacher_choice == "0":
            pass

        else:
            print("Invalid choice!")

    elif choice == "2":
        if not questions:
            print("No questions available.")
        else:
            score = 0
            for q in questions:
                print(q["question"])
                print("A:", q["options"][0])
                print("B:", q["options"][1])
                print("C:", q["options"][2])
                print("D:", q["options"][3])
                answer = input("Enter your answer (A/B/C/D): ")
                while answer.upper() not in ['A', 'B', 'C', 'D']:
                    print("Invalid answer. Please enter A, B, C or D.")
                    answer = input("Enter your answer (A/B/C/D): ")
                if answer.upper() == q["answer"]:
                    score += 1
                    print("Correct answer!")
                else:
                    print("Wrong answer. The correct answer is:", q["answer"])
            print("Your final score is:", score)

    elif choice == "0":
        break

    else:
        print("Invalid choice!")
