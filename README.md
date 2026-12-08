# QuizCraft – Football Quiz Trainer ⚽

## About the Project

QuizCraft is a Python-based interactive football quiz application developed as part of my Week 2 Python Internship at SkillMe.

Building on my Week 1 Football Quiz Game, I upgraded the application using Object-Oriented Programming, multiple quiz categories and JSON-based progress tracking.

Players can test their football knowledge through different categories, answer questions and track their progress.

## Features

- Four football quiz categories.
- Multiple-choice and typed-answer questions.
- Object-Oriented Programming (OOP).
- Individual player profiles.
- JSON-based progress storage.
- Best score and attempt tracking.
- Practice mistakes mode.
- Player statistics dashboard.
- Persistent progress across application sessions.

## Football Categories

1. International Football
2. Football Legends
3. Club Football
4. Football Rules

## Technologies Used

- Python 3
- Object-Oriented Programming (OOP)
- JSON
- datetime module
- File Handling

## Project Structure

```text
Python_Quiz_Game/
│
├── questions.txt
├── quiz.py
├── main.py
├── models.py
├── storage.py
├── decks.json
├── progress.json
└── README.md
```

## How to Run

1. Install Python 3.
2. Clone this repository.
3. Open the project in VS Code.
4. Open the terminal.
5. Run:

```bash
python main.py
```

6. Enter your name and select a football quiz category.

## Progress Storage

Player scores, quiz attempts and best scores are stored in `progress.json`.

Each player has separate statistics, which remain available after closing and reopening the application.

## Learning Outcomes

- Python classes and objects.
- Reading and writing JSON files.
- Modular programming.
- Exception handling.
- Application development and testing.
- Tracking player performance using structured data.

## Internship

Developed as part of the SkillMe Remote Python Internship – Week 2.