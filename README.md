# Python JSON Quiz App

A command-line quiz game built with Python. Questions are stored in a JSON file, the app picks random questions, checks your answers, and saves your scores so you can see the top 3 results.

## Features

- Questions loaded from `questions.json`
- Choose a category (Python, General Knowledge, or All)
- 5 random questions each round
- Input validation (only accepts valid option numbers)
- Shows final score and percentage
- Saves every result to `scores.json`
- Shows the top 3 scores after each round
- Skips broken questions instead of crashing
- Handles a missing or invalid JSON file safely

## Requirements

- Python 3.6 or higher
- No external libraries needed (uses only `json`, `random` and `datetime`)

## How to Run

1. Download or clone this repository
2. Keep `main.py` and `questions.json` in the same folder
3. Open a terminal in that folder and run:

```
python main.py
```

## Example Run

This is what you will see when you play (shortened to 3 questions):

```
Enter your name: Asha

Choose a category:
  1. General Knowledge
  2. Python
  3. All
Enter choice (1-3): 2

Q1. Which keyword is used to define a function in Python?
  1. func
  2. define
  3. def
  4. function
Enter choice (1-4): 3
Correct!

Q2. What is the output of 10 // 3?
  1. 3.33
  2. 3
  3. 4
  4. 1
Enter choice (1-4): 1
Wrong. The answer was: 3

Q3. Which method adds an item to the end of a list?
  1. add()
  2. insert()
  3. append()
  4. push()
Enter choice (1-4): 3
Correct!

Asha, you scored 4/5 (80%)

--- Top 3 Scores ---
1. Asha - 4/5 (80%) [Python] 2026-12-31

Play again? (y/n): n
Thanks for playing!
```

If you type something invalid, the app asks again instead of crashing:

```
Enter choice (1-4): hello
Please enter a number between 1 and 4
Enter choice (1-4): 7
Please enter a number between 1 and 4
Enter choice (1-4): 2
```

## How Questions Are Stored

Each question in `questions.json` looks like this:

```json
{
    "category": "Python",
    "question": "Which keyword is used to define a function in Python?",
    "options": ["func", "define", "def", "function"],
    "answer": 2
}
```

`answer` is the position of the correct option, counting from 0. So `2` means the third option ("def").

### Adding your own questions

Add a new block like the one above to `questions.json`. If you use a new category name, it appears in the menu automatically. A question missing any of the four keys, or with an answer number that doesn't match the options, is skipped.

## How Scores Are Saved

After each round, a result is added to `scores.json`:

```json
{
    "name": "Asha",
    "category": "Python",
    "score": 4,
    "total": 5,
    "percentage": 80.0,
    "date": "2026-12-31"
}
```

The file is created automatically the first time you finish a quiz.

## Project Structure

```
python-json-quiz-app/
├── main.py           # main program
├── questions.json    # question bank
├── scores.json       # created automatically after the first game
└── README.md
```

## Concepts Practiced

- Reading and writing JSON files (`json.load`, `json.dump`)
- Exception handling (`FileNotFoundError`, `JSONDecodeError`)
- Input validation with loops
- Lists of dictionaries
- Random selection with `random.sample`
- Sorting with `sorted` and `lambda`
- Keeping logic in small, separate functions

## Future Improvements

- Difficulty levels (easy, medium, hard)
- Timer for each question
- Option to choose the number of questions

## Author

Your Name
