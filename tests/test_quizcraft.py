
import json

import api
import storage
from models import Question


# Test 1: Answer checking with extra spaces and different letter cases
def test_answer_checking():
    question = Question(
        question_id="q1",
        text="What is the capital of France?",
        answer="Paris"
    )

    assert question.check("  pArIs  ") is True


# Test 2: Multiple-choice answer checking
def test_multiple_choice_answer():
    question = Question(
        question_id="q2",
        text="Which planet is known as the Red Planet?",
        answer="Mars",
        choices=["Earth", "Mars", "Venus", "Jupiter"]
    )

    assert question.check("B") is True
    assert question.check("A") is False


# Test 3: Loading a quiz deck from a JSON file
def test_load_decks(tmp_path, monkeypatch):
    sample_data = {
        "decks": [
            {
                "name": "Test Football",
                "description": "A test deck",
                "questions": [
                    {
                        "id": "q1",
                        "text": "How many players are in a football team on the field?",
                        "answer": "11",
                        "choices": ["9", "10", "11", "12"]
                    }
                ]
            }
        ]
    }

    test_file = tmp_path / "test_decks.json"

    test_file.write_text(
        json.dumps(sample_data),
        encoding="utf-8"
    )

    monkeypatch.setattr(storage, "DECKS_FILE", str(test_file))

    decks = storage.load_decks()

    assert "Test Football" in decks
    assert len(decks["Test Football"].get_questions()) == 1


# Test 4: Converting sample API JSON into quiz questions
def test_fetch_questions_from_sample_api(monkeypatch):

    sample_response = {
        "response_code": 0,
        "results": [
            {
                "category": "General Knowledge",
                "type": "multiple",
                "difficulty": "easy",
                "question": "What is the capital of France?",
                "correct_answer": "Paris",
                "incorrect_answers": [
                    "London",
                    "Berlin",
                    "Madrid"
                ]
            }
        ]
    }

    class MockResponse:
        def raise_for_status(self):
            pass

        def json(self):
            return sample_response

    def mock_get(*args, **kwargs):
        return MockResponse()

    monkeypatch.setattr(api.requests, "get", mock_get)

    questions = api.fetch_questions(amount=1)

    assert len(questions) == 1
    assert questions[0].text == "What is the capital of France?"
    assert questions[0].answer == "Paris"
    assert len(questions[0].choices) == 4
