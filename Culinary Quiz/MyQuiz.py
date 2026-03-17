# MyQuiz.py
# Malaysian Culinary Food Knowledge Quiz Program

import os

QUESTION_FILE = "Questions.txt"
ANSWER_FILE = "Answers.txt"


def load_questions():
    questions = []

    with open(QUESTION_FILE, "r") as file:
        for line in file:

            # Skip empty lines
            if line.strip() == "":
                continue

            parts = line.strip().split("|")
            q_type = parts[0]

            if q_type == "A":
                question = {
                    "type": "A",
                    "question": parts[1],
                    "options": parts[2:6],
                    "answer": int(parts[6])
                }

            elif q_type == "B":
                question = {
                    "type": "B",
                    "question": parts[1],
                    "image": parts[2],
                    "options": parts[3:7],
                    "answer": int(parts[7])
                }

            questions.append(question)

    return questions


def run_quiz():

    questions = load_questions()

    name = input("Enter your name: ")

    print("\nWelcome", name)
    print("Malaysian Food Knowledge Quiz\n")

    answers = []
    score = 0

    for i, q in enumerate(questions):

        print("\nQuestion", i + 1)
        print(q["question"])

        if q["type"] == "B":
            print("Image file:", q["image"])

        for j, option in enumerate(q["options"]):
            print(j + 1, ".", option)

        # Input validation
        while True:
            try:
                user_answer = int(input("Enter your answer (1-4): "))
                if 1 <= user_answer <= 4:
                    break
                else:
                    print("Please enter a number between 1 and 4.")
            except:
                print("Invalid input. Enter a number.")

        answers.append(user_answer)

        if user_answer == q["answer"]:
            score += 1

    print("\nQuiz Completed!")
    print("Your Score:", score, "/", len(questions))

    # Save results
    with open(ANSWER_FILE, "a") as file:
        file.write(name + "," + ",".join(map(str, answers)) + "," + str(score) + "\n")

    print("Your answers have been saved.")


run_quiz()