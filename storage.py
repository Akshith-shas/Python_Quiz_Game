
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

    # Create a new player if they don't exist
    if player_name not in players:
        players[player_name] = {
            "decks": {}
        }

    player = players[player_name]

    deck_name = result["deck"]

    # Create a new deck record if necessary
    if deck_name not in player["decks"]:
        player["decks"][deck_name] = {
            "attempts": [],
            "best_score": 0
        }

    deck_data = player["decks"][deck_name]

    # Store this attempt
    deck_data["attempts"].append(result)

    # Update the highest percentage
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
