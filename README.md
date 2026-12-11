# QuizCraft – Football Quiz Trainer ⚽

## About the Project

QuizCraft is a Python-based interactive quiz application developed as part of my Python Internship at SkillMe.

Starting with a basic Football Quiz Game in Week 1, I progressively upgraded the application using Object-Oriented Programming, multiple quiz categories, JSON-based progress tracking, online API integration, and a Flask web interface.

In Week 3, I integrated the **Open Trivia Database (OpenTDB) API**, allowing players to fetch questions from different topics, select difficulty levels, and save online questions as permanent quiz decks for offline practice.

In Week 4, I developed a browser-based interface using **Flask** and added automated tests using **pytest**.

Players can enjoy quizzes through the command-line application and the Flask web interface while tracking their performance.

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

### Flask Web Application
- Browser-based quiz interface.
- Display available quiz categories.
- Enter a player name before starting.
- Answer questions one at a time.
- View final scores and percentages.
- Review incorrectly answered questions and correct answers.
- Save quiz results to JSON progress storage.
- View player statistics, attempts and best scores.
- Responsive CSS styling for mobile screens.

### Automated Testing
- Answer checking with extra spaces and different letter cases.
- Multiple-choice answer validation.
- Quiz deck loading from sample JSON data.
- API question conversion using mocked sample data.
- Four automated tests using pytest, without making real API requests.

## Football Categories

1. International Football
2. Football Legends
3. Club Football
4. Football Rules

Players can also create additional quiz decks using downloaded online questions.

## Technologies Used

- Python 3
- Object-Oriented Programming (OOP)
- Flask
- HTML and CSS
- JSON
- Requests library
- Open Trivia Database API
- REST API integration
- pytest
- Mocking for API testing
- HTML entity decoding
- Random module
- File handling
- Exception handling

## Project Structure

```text
Python_Quiz_Game/
│
├── app.py
├── main.py
├── models.py
├── storage.py
├── api.py
├── decks.json
├── questions.txt
├── quiz.py
├── progress.json
│
├── templates/
│   ├── home.html
│   ├── start_quiz.html
│   ├── quiz.html
│   └── results.html
│
├── static/
│   └── style.css
│
├── tests/
│   └── test_quizcraft.py
│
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

### 4. Create and Activate a Virtual Environment

For Windows PowerShell:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
```

### 5. Install Required Dependencies

```bash
python -m pip install flask requests pytest
```

## Running the Application

### Command-Line Version

Run:

```bash
python main.py
```

Enter your name and choose an option from the main menu.

### Flask Web Version

Run:

```bash
python app.py
```

Open the following URL in your browser:

```text
http://127.0.0.1:5000
```

Choose a quiz category, enter your player name and start playing.

## Main Menu – Command-Line Version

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

## Flask Web Interface

The Flask application provides a browser-based way to play the available local quiz decks.

Players can:
1. Select a quiz category.
2. Enter their name.
3. Answer questions one at a time.
4. Submit answers and complete the quiz.
5. View their final score and percentage.
6. Review mistakes and correct answers.
7. Check player statistics.

The web interface uses Flask sessions to maintain quiz progress while the player answers questions.

The browser-based Online Quiz section is currently planned for a future update.

## Progress Storage

Player scores, quiz attempts and best scores are stored in `progress.json`.

Each player has separate statistics, which remain available after closing and reopening the application.

## Automated Testing

The project uses pytest to verify important functionality.

Run the tests using:

```bash
python -m pytest -v
```

Current test coverage includes:
- Answer checking.
- Multiple-choice answer checking.
- Loading quiz decks from JSON.
- Converting sample API JSON responses into quiz questions.

The API test uses mocked sample data, so it does not depend on a live internet connection.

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
- Developing web applications using Flask.
- Creating HTML templates and CSS styling.
- Managing application sessions.
- Writing automated tests using pytest.
- Mocking API responses during testing.

## Internship

Developed as part of the SkillMe Remote Python Internship.

- **Week 1:** Basic Python Football Quiz Game.
- **Week 2:** QuizCraft – OOP, multiple categories and progress tracking.
- **Week 3:** Online API Integration and Offline Quiz Support.
- **Week 4:** Flask Web Interface and Automated Testing.

## GitHub Repository

https://github.com/Akshith-shas/Python_Quiz_Game