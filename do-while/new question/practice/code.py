questions = {}
users = {}

while True:
    print("\nMain Menu:")
    print("1. Teacher")
    print("2. Student")
    print("3. Exit")
    choice = input("Enter your choice: ")

    if choice == "1":
        while True:
            print("\nTeacher Menu:")
            print("1. Add question")
            print("2. Remove question")
            print("3. Update question")
            print("4. Delete question")
            print("5. Display questions")
            print("0. Exit")
            teacher_choice = input("Enter your choice: ")

            if teacher_choice == "1":
                question = input("Enter question: ")
                if question in questions:
                    print("Question already exists.")
                else:
                    options = {}
                    for i in range(4):
                        option = input(f"Enter option {chr(65 + i)}: ")
                        options[chr(65 + i)] = option
                    correct_ans = input("Enter correct answer (A/B/C/D): ").upper()
                    while correct_ans not in options:
                        print("Invalid answer. Please enter A, B, C, or D.")
                        correct_ans = input("Enter correct answer (A/B/C/D): ").upper()
                    questions[question] = {"options": options, "correct": correct_ans}
                    print("Question added.")

            elif teacher_choice == "2":
                question = input("Enter question to remove: ")
                if question in questions:
                    del questions[question]
                    print("Question removed.")
                else:
                    print("Question not found.")

            elif teacher_choice == "3":
                question = input("Enter question to update: ")
                if question in questions:
                    options = {}
                    for i in range(4):
                        option = input(f"Enter option {chr(65 + i)}: ")
                        options[chr(65 + i)] = option
                    correct_ans = input("Enter correct answer (A/B/C/D): ").upper()
                    while correct_ans not in options:
                        print("Invalid answer. Please enter A, B, C, or D.")
                        correct_ans = input("Enter correct answer (A/B/C/D): ").upper()
                    questions[question] = {"options": options, "correct": correct_ans}
                    print("Question updated.")
                else:
                    print("Question not found.")

            elif teacher_choice == "4":
                question = input("Enter question to delete: ")
                if question in questions:
                    del questions[question]
                    print("Question deleted.")
                else:
                    print("Question not found.")

            elif teacher_choice == "5":
                if not questions:
                    print("No questions available.")
                else:
                    for question, details in questions.items():
                        print(f"Question: {question}")
                        for option, value in details["options"].items():
                            print(f"{option}: {value}")
                        print(f"Correct: {details['correct']}")

            elif teacher_choice == "0":
                break

            else:
                print("Invalid choice. Try again.")

    elif choice == "2":
        if not questions:
            print("No questions available.")
        else:
            score = 0
            for question, details in questions.items():
                print(f"Question: {question}")
                for option, value in details["options"].items():
                    print(f"{option}: {value}")
                ans = input("Enter your answer (A/B/C/D): ").upper()
                while ans not in details["options"]:
                    print("Invalid answer. Please enter A, B, C, or D.")
                    ans = input("Enter your answer (A/B/C/D): ").upper()
                if ans == details["correct"]:
                    print("Correct!")
                    score += 1
                else:
                    print(f"Wrong. Correct answer was {details['correct']}.")
            print(f"Your final score is {score} out of {len(questions)}.")

    elif choice == "3":
        break

    else:
        print("Invalid choice. Try again.")
