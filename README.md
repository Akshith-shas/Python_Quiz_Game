# QuizCraft – Football Quiz Trainer ⚽

## About the Project

QuizCraft is a Python-based interactive quiz application developed as part of my Python Internship at SkillMe.

Starting with a basic Football Quiz Game in Week 1, I progressively upgraded the application using Object-Oriented Programming, multiple quiz categories, JSON-based progress tracking and online API integration.

In Week 3, I integrated the **Open Trivia Database (OpenTDB) API**, allowing players to fetch questions from different topics, select difficulty levels and save online questions as permanent quiz decks for offline practice.

Players can enjoy quizzes both online and offline while tracking their performance.

## Features

### Local Quiz Features
- Four football quiz categories.
- Multiple-choice and typed-answer questions.
- Object-Oriented Programming (OOP).
- Individual player profiles.
- JSON-based progress storage.
- Best score and attempt tracking.
- Practice mistakes mode.
- Player statistics dashboard.
- Persistent progress across application sessions.

### Online Quiz Features
- Fetch questions from the Open Trivia Database API.
- Choose between 5 and 10 questions.
- Select Easy, Medium, Hard or Any difficulty.
- Automatically shuffle answer choices.
- Decode HTML entities in questions and answers.
- Display correct answers and calculate quiz scores.
- Save online questions as new permanent quiz decks.
- Play saved online quizzes without an internet connection.
- Handle network errors and API failures gracefully.

## Football Categories

1. International Football
2. Football Legends
3. Club Football
4. Football Rules

Players can also create additional quiz decks using downloaded online questions.

## Technologies Used

- Python 3
- Object-Oriented Programming (OOP)
- JSON
- Requests library
- Open Trivia Database API
- REST API integration
- HTML entity decoding
- Random module
- datetime module
- File Handling
- Exception Handling

## Project Structure

```text
Python_Quiz_Game/
│
├── questions.txt
├── quiz.py
├── main.py
├── models.py
├── storage.py
├── api.py
├── decks.json
├── progress.json
├── README.md
└── .gitignore
```

## Installation and Setup

### 1. Install Python

Install Python 3 on your system.

### 2. Clone the Repository

```bash
git clone https://github.com/Akshith-shas/Python_Quiz_Game.git
```

### 3. Open the Project

Open the project folder in VS Code.

### 4. Install Required Dependency

```bash
python -m pip install requests
```

### 5. Run the Application

```bash
python main.py
```

Enter your name and choose an option from the main menu.

## Main Menu

1. Play Quiz
2. View My Statistics
3. Practise My Mistakes
4. Online Quiz
5. Quit

## Online API Integration

QuizCraft uses the Open Trivia Database API to retrieve multiple-choice questions.

API endpoint:

```text
https://opentdb.com/api.php
```

The application uses the Python Requests library to send HTTP requests and receive JSON responses.

It also uses:
- Request timeouts to avoid waiting indefinitely.
- API response-code validation.
- HTML entity decoding using `html.unescape()`.
- Random shuffling of answer choices.
- Exception handling for network and API errors.

## Offline Quiz Support

Players can save downloaded online questions as new quiz decks.

Saved questions are stored in `decks.json` and become available in the local quiz categories after restarting the application.

This allows players to practise previously downloaded questions without an internet connection.

## Progress Storage

Player scores, quiz attempts and best scores are stored in `progress.json`.

Each player has separate statistics, which remain available after closing and reopening the application.

## Learning Outcomes

Through this project, I learned:

- Python classes and objects.
- Reading and writing JSON files.
- Modular programming.
- REST API integration.
- Sending HTTP requests using Python Requests.
- Processing API responses and JSON data.
- HTML entity decoding.
- Randomizing multiple-choice options.
- Exception and network error handling.
- Saving and loading dynamic quiz data.
- Building applications with online and offline functionality.

## Internship

Developed as part of the SkillMe Remote Python Internship.

- Week 1: Basic Python Football Quiz Game.
- Week 2: QuizCraft – OOP, multiple categories and progress tracking.
- Week 3: Online API Integration and Offline Quiz Support.
