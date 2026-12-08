
from models import QuizSession

from storage import (
    load_decks,
    load_progress,
    save_result,
    get_player_stats,
    get_last_mistakes
)


def show_menu():
    """Display the main menu."""

    print("\n" + "=" * 45)
    print("       QUIZCRAFT - FOOTBALL QUIZ")
    print("=" * 45)

    print("1. Play Quiz")
    print("2. View My Statistics")
    print("3. Practise My Mistakes")
    print("4. Quit")

    print("=" * 45)


def choose_deck(decks):
    """Allow the player to select a football category."""

    deck_list = list(decks.values())

    print("\nAVAILABLE FOOTBALL CATEGORIES")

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

    # Load football quiz categories
    decks = load_decks()

    if not decks:
        print("No quiz categories available.")
        return

    print(f"\nWelcome, {player_name}!")

    while True:

        show_menu()

        choice = input("\nEnter your choice (1-4): ").strip()

        if choice == "1":

            deck = choose_deck(decks)

            if deck:
                play_quiz(player_name, deck)

        elif choice == "2":

            show_stats(player_name)

        elif choice == "3":

            practise_mistakes(player_name, decks)

        elif choice == "4":

            print(f"\nThank you for playing, {player_name}!")
            print("Your progress has been saved.")
            print("See you again!")

            break

        else:
            print("\nInvalid choice. Please try again.")


if __name__ == "__main__":
    main()
