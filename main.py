
from types import SimpleNamespace

from models import QuizSession
from api import fetch_questions

from storage import (
    load_decks,
    load_progress,
    save_result,
    get_player_stats,
    get_last_mistakes,
    save_deck
)


def show_menu():
    """Display the main menu."""

    print("\n" + "=" * 45)
    print("       QUIZCRAFT - FOOTBALL QUIZ")
    print("=" * 45)

    print("1. Play Quiz")
    print("2. View My Statistics")
    print("3. Practise My Mistakes")
    print("4. Online Quiz")
    print("5. Quit")

    print("=" * 45)


def choose_deck(decks):
    """Allow the player to select a quiz category."""

    deck_list = list(decks.values())

    print("\nAVAILABLE QUIZ CATEGORIES")

    for index, deck in enumerate(deck_list, start=1):
        print(f"{index}. {deck.name}")
        print(f"   {deck.description}")

    try:
        choice = int(input("\nChoose a category: "))

        if 1 <= choice <= len(deck_list):
            return deck_list[choice - 1]

        print("Invalid selection!")

    except ValueError:
        print("Please enter a valid number.")

    return None


def play_quiz(player_name, deck, questions=None):
    """Start a quiz and save the result."""

    is_practice = questions is not None

    if questions is not None and not questions:
        print("No mistakes found!")
        return

    session = QuizSession(
        player_name=player_name,
        deck=deck,
        questions=questions
    )

    result = session.run()

    if not is_practice:
        save_result(player_name, result)
        print("\nYour progress has been saved!")

    else:
        print("\nPractice completed!")
        print("Your official statistics are unchanged.")


def online_quiz(player_name):
    """Fetch, play and optionally save online questions."""

    print("\n========== ONLINE QUIZ ==========")

    # Ask for the number of questions
    try:
        amount = int(input("How many questions? (5-10): "))

        if amount < 5 or amount > 10:
            print("Please choose between 5 and 10 questions.")
            return

    except ValueError:
        print("Please enter a valid number.")
        return

    # Ask for difficulty
    print("\nChoose difficulty:")
    print("1. Easy")
    print("2. Medium")
    print("3. Hard")
    print("4. Any difficulty")

    difficulty_choice = input("\nEnter your choice (1-4): ").strip()

    difficulty_options = {
        "1": "easy",
        "2": "medium",
        "3": "hard",
        "4": None
    }

    if difficulty_choice not in difficulty_options:
        print("Invalid difficulty selection.")
        return

    difficulty = difficulty_options[difficulty_choice]

    print("\nFetching online questions...")

    # Fetch questions from Open Trivia Database
    questions = fetch_questions(amount, difficulty)

    if not questions:
        print("\nOnline quiz could not start.")
        print("You can still play your saved local quizzes.")
        return

    print(f"\nSuccessfully fetched {len(questions)} questions!")

    # Create a temporary deck for the online quiz
    online_deck = SimpleNamespace(name="Online Quiz")

    # Start the quiz
    session = QuizSession(
        player_name=player_name,
        deck=online_deck,
        questions=questions
    )

    result = session.run()

    # Save online quiz score
    save_result(player_name, result)

    print("\nYour online quiz progress has been saved!")

    # Ask whether the player wants to save questions offline
    save_choice = input(
        "\nWould you like to save these questions "
        "for offline practice? (Y/N): "
    ).strip().upper()

    if save_choice == "Y":

        deck_name = input(
            "\nEnter a name for your new quiz deck: "
        ).strip()

        if not deck_name:
            print("Deck name cannot be empty.")
            return

        description = (
            "Online quiz questions saved for offline practice."
        )

        save_deck(deck_name, description, questions)

    elif save_choice == "N":

        print("\nQuestions were not saved as a new deck.")

    else:

        print("\nInvalid choice. Questions were not saved.")


def show_stats(player_name):
    """Display player statistics."""

    stats = get_player_stats(player_name)

    print("\n" + "=" * 45)
    print(f"       {player_name.upper()}'S STATISTICS")
    print("=" * 45)

    if not stats:
        print("No quiz attempts yet. Start playing!")
        return

    for deck_name, data in stats.items():

        attempts = data.get("attempts", [])

        best_score = data.get("best_score", 0)

        print(f"\nCategory       : {deck_name}")
        print(f"Total Attempts : {len(attempts)}")
        print(f"Best Score     : {best_score}%")

        if attempts:
            latest = attempts[-1]

            print(
                f"Last Score     : "
                f"{latest['score']}/{latest['total']}"
            )

    print("\n" + "=" * 45)


def practise_mistakes(player_name, decks):
    """Allow players to retry previously incorrect questions."""

    deck = choose_deck(decks)

    if deck is None:
        return

    mistakes = get_last_mistakes(player_name, deck.name)

    if not mistakes:
        print("\nNo mistakes available in this category.")
        return

    mistake_questions = [
        question
        for question in deck.get_questions()
        if question.id in mistakes
    ]

    print(f"\nYou have {len(mistake_questions)} questions to practise.")

    play_quiz(
        player_name,
        deck,
        questions=mistake_questions
    )


def main():
    """Main application function."""

    print("\nWelcome to QuizCraft!")
    print("Your Football Knowledge Challenge!")

    player_name = input("\nEnter your name: ").strip()

    if not player_name:
        print("Player name cannot be empty.")
        return

    # Create progress.json automatically if needed
    load_progress()

    # Load all available quiz categories
    decks = load_decks()

    if not decks:
        print("No quiz categories available.")
        return

    print(f"\nWelcome, {player_name}!")

    while True:

        show_menu()

        choice = input("\nEnter your choice (1-5): ").strip()

        if choice == "1":

            deck = choose_deck(decks)

            if deck:
                play_quiz(player_name, deck)

        elif choice == "2":

            show_stats(player_name)

        elif choice == "3":

            practise_mistakes(player_name, decks)

        elif choice == "4":

            online_quiz(player_name)

        elif choice == "5":

            print(f"\nThank you for playing, {player_name}!")
            print("Your progress has been saved.")
            print("See you again!")

            break

        else:
            print("\nInvalid choice. Please try again.")


if __name__ == "__main__":
    main()
