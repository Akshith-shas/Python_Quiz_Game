
from datetime import datetime


class Question:
    """Represents one quiz question."""

    def __init__(self, question_id, text, answer, choices=None):
        self.id = question_id
        self.text = text
        self.answer = answer
        self.choices = choices or []

    def check(self, user_answer):
        """Check whether the player's answer is correct."""

        user_answer = user_answer.strip()

        # Convert A, B, C, D into actual choices
        if self.choices:
            letter = user_answer.upper()

            if letter in ["A", "B", "C", "D"]:
                index = ord(letter) - ord("A")

                if index < len(self.choices):
                    user_answer = self.choices[index]

        return user_answer.casefold() == self.answer.strip().casefold()


class Deck:
    """Organises questions into a subject-wise deck."""

    def __init__(self, name, description, questions):
        self.name = name
        self.description = description

        self.questions = [
            Question(
                question_id=q["id"],
                text=q["text"],
                answer=q["answer"],
                choices=q.get("choices")
            )
            for q in questions
        ]

    def get_questions(self):
        return self.questions


class QuizSession:
    """Runs a quiz session and calculates results."""

    def __init__(self, player_name, deck, questions=None):
        self.player_name = player_name
        self.deck = deck
        self.questions = (
            questions if questions is not None
            else deck.get_questions()
        )

    def run(self):

        score = 0
        wrong_questions = []

        print("\n" + "=" * 45)
        print(f" QUIZCRAFT - {self.deck.name.upper()}")
        print("=" * 45)

        for number, question in enumerate(self.questions, start=1):

            print(f"\nQuestion {number}: {question.text}")

            if question.choices:
                for index, choice in enumerate(question.choices):
                    letter = chr(65 + index)
                    print(f"{letter}) {choice}")

            user_answer = input("\nYour answer: ")

            if question.check(user_answer):
                print("Correct answer!")
                score += 1

            else:
                print("Wrong answer!")
                print(f"Correct answer: {question.answer}")
                wrong_questions.append(question.id)

        total = len(self.questions)

        percentage = (score / total * 100) if total else 0

        result = {
            "deck": self.deck.name,
            "score": score,
            "total": total,
            "percentage": round(percentage, 2),
            "date": datetime.now().isoformat(timespec="seconds"),
            "wrong_questions": wrong_questions
        }

        print("\n========== QUIZ RESULT ==========")
        print(f"Player: {self.player_name}")
        print(f"Category: {self.deck.name}")
        print(f"Score: {score}/{total}")
        print(f"Percentage: {percentage:.2f}%")
        print("=================================")

        return result
