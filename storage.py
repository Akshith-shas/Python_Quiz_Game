
import json
import os

from models import Deck


# File names
DECKS_FILE = "decks.json"
PROGRESS_FILE = "progress.json"


def load_decks():
    """Load all quiz decks from decks.json."""

    try:
        with open(DECKS_FILE, "r", encoding="utf-8") as file:
            data = json.load(file)

        decks = {}

        for item in data["decks"]:

            deck = Deck(
                name=item["name"],
                description=item.get("description", ""),
                questions=item["questions"]
            )

            decks[deck.name] = deck

        return decks

    except FileNotFoundError:
        print("Error: decks.json not found!")
        return {}

    except (json.JSONDecodeError, KeyError, TypeError) as error:
        print(f"Error loading decks: {error}")
        return {}


def load_progress():
    """Load existing player progress."""

    if not os.path.exists(PROGRESS_FILE):
        save_progress({"players": {}})
        return {"players": {}}

    try:
        with open(PROGRESS_FILE, "r", encoding="utf-8") as file:
            data = json.load(file)

        if not isinstance(data, dict) or not isinstance(
            data.get("players"), dict
        ):
            raise ValueError("Invalid progress file structure.")

        return data

    except (json.JSONDecodeError, ValueError):
        print("Warning: Invalid progress file. Starting fresh.")

        progress = {"players": {}}
        save_progress(progress)

        return progress


def save_progress(progress):
    """Save player progress into progress.json."""

    with open(PROGRESS_FILE, "w", encoding="utf-8") as file:
        json.dump(progress, file, indent=4)


def save_result(player_name, result):
    """Save quiz results for a particular player."""

    progress = load_progress()

    players = progress["players"]

    if player_name not in players:
        players[player_name] = {
            "decks": {}
        }

    player = players[player_name]

    deck_name = result["deck"]

    if deck_name not in player["decks"]:
        player["decks"][deck_name] = {
            "attempts": [],
            "best_score": 0
        }

    deck_data = player["decks"][deck_name]

    deck_data["attempts"].append(result)

    deck_data["best_score"] = max(
        deck_data["best_score"],
        result["percentage"]
    )

    save_progress(progress)


def get_player_stats(player_name):
    """Retrieve statistics for one player."""

    progress = load_progress()

    player = progress["players"].get(player_name)

    if not player:
        return {}

    return player.get("decks", {})


def get_last_mistakes(player_name, deck_name):
    """Get incorrectly answered questions from the last attempt."""

    stats = get_player_stats(player_name)

    deck_data = stats.get(deck_name)

    if not deck_data or not deck_data["attempts"]:
        return []

    last_attempt = deck_data["attempts"][-1]

    return last_attempt.get("wrong_questions", [])


def save_deck(deck_name, description, questions):
    """Save online questions as a permanent deck in decks.json."""

    try:
        with open(DECKS_FILE, "r", encoding="utf-8") as file:
            data = json.load(file)

        # Check whether this deck name already exists
        for deck in data["decks"]:
            if deck["name"].casefold() == deck_name.casefold():
                print("A deck with this name already exists!")
                return False

        # Convert Question objects into dictionaries
        question_data = []

        for question in questions:
            question_data.append({
                "id": question.id,
                "text": question.text,
                "answer": question.answer,
                "choices": question.choices
            })

        # Create the new deck
        new_deck = {
            "name": deck_name,
            "description": description,
            "questions": question_data
        }

        data["decks"].append(new_deck)

        # Save everything back into decks.json
        with open(DECKS_FILE, "w", encoding="utf-8") as file:
            json.dump(data, file, indent=4, ensure_ascii=False)

        print(f"\nDeck '{deck_name}' saved successfully!")
        return True

    except (FileNotFoundError, json.JSONDecodeError, KeyError, TypeError) as error:
        print(f"Error saving deck: {error}")
        return False
