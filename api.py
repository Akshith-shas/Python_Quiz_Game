
import requests
import html
import random

from models import Question


def fetch_questions(amount, difficulty=None):
    """Fetch questions from the Open Trivia Database API."""

    url = "https://opentdb.com/api.php"

    params = {
        "amount": amount,
        "type": "multiple"
    }

    if difficulty:
        params["difficulty"] = difficulty

    try:
        response = requests.get(url, params=params, timeout=10)
        response.raise_for_status()

        data = response.json()

        if data["response_code"] != 0:
            print("Unable to fetch questions. Please try again.")
            return []

        questions = []

        for index, item in enumerate(data["results"]):

            # Decode HTML entities
            question_text = html.unescape(item["question"])
            correct_answer = html.unescape(item["correct_answer"])

            incorrect_answers = [
                html.unescape(answer)
                for answer in item["incorrect_answers"]
            ]

            # Combine and shuffle choices
            choices = incorrect_answers + [correct_answer]
            random.shuffle(choices)

            # Create Question object
            question = Question(
                question_id=f"online_{index + 1}",
                text=question_text,
                answer=correct_answer,
                choices=choices
            )

            questions.append(question)

        return questions

    except requests.exceptions.Timeout:
        print("The request timed out. Please try again.")
        return []

    except requests.exceptions.RequestException:
        print("Network error. Please check your internet connection.")
        return []

    except (ValueError, KeyError, TypeError) as error:
        print("Unexpected API response:", error)
        return []
