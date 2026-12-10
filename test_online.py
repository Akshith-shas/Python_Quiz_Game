
from api import fetch_questions

print("Fetching 5 online questions...")

questions = fetch_questions(5, difficulty="easy")

if questions:
    print(f"\nSuccessfully fetched {len(questions)} questions!")

    for question in questions:
        print("\nQuestion:", question.text)
        print("Choices:", question.choices)
        print("Correct Answer:", question.answer)
else:
    print("\nNo questions received.")
