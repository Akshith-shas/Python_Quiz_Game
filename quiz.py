
import random

def load_questions(path):
    questions = []

    with open(path, "r", encoding="utf-8") as file:
        for line in file:
            line = line.strip()

            if not line:
                continue

            if "|" not in line:
                print("Skipping invalid line:", line)
                continue

            question, answer = line.split("|", 1)

            if not question.strip() or not answer.strip():
                continue

            questions.append({
                "question": question.strip(),
                "answer": answer.strip()
            })

    return questions

def ask_question(q):
    print("\n" + q["question"])

    user_answer = input("Your answer: ")

    correct_answer = q["answer"].strip().lower()
    user_answer = user_answer.strip().lower()

    if user_answer == correct_answer:
        print("Correct answer!")
        return True
    else:
        print("Wrong answer!")
        print("Correct answer:", q["answer"])
        return False

def play_quiz():

    questions = load_questions("questions.txt")

    if not questions:
        print("No questions available!")
        return

    random.shuffle(questions)

    total = int(input(
        f"How many questions do you want to answer? (1-{len(questions)}): "
    ))

    if total < 1 or total > len(questions):
        print("Invalid number of questions!")
        return

    selected_questions = questions[:total]

    score = 0
    wrong_answers = []

    for q in selected_questions:

        result = ask_question(q)

        if result:
            score += 1
        else:
            wrong_answers.append(q)

    percentage = (score / total) * 100

    print("\n========== QUIZ RESULTS ==========")
    print("Total questions:", total)
    print("Correct answers:", score)
    print("Wrong answers:", total - score)
    print(f"Percentage: {percentage:.2f}%")

    if wrong_answers:
        print("\nQuestions you answered incorrectly:")

        for q in wrong_answers:
            print("Question:", q["question"])
            print("Correct answer:", q["answer"])

    print("==================================")

def main():

    while True:

        play_quiz()

        choice = input("\nPlay again? (y/n): ").strip().lower()

        if choice != "y":
            print("Thanks for playing Football Quiz!")
            break


main()
