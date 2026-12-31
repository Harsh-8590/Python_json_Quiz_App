import json
import random
from datetime import datetime

QUESTIONS_FILE = "question.json"
SCORES_FILE = "scores.json"
TOTAL_QUESTIONS = 5


def is_valid(q):
    if not all(key in q for key in ("question", "options", "answer", "category")):
        return False
    return isinstance(q["answer"], int) and 0 <= q["answer"] < len(q["options"])


def load_questions():
    try:
        with open(QUESTIONS_FILE, "r") as f:
            questions = json.load(f)
    except FileNotFoundError:
        print("Could not find questions.json")
        return []
    except json.JSONDecodeError:
        print("questions.json is not valid JSON")
        return []
    return [q for q in questions if is_valid(q)]


def load_scores():
    try:
        with open(SCORES_FILE, "r") as f:
            return json.load(f)
    except (FileNotFoundError, json.JSONDecodeError):
        return []


def save_scores(scores):
    with open(SCORES_FILE, "w") as f:
        json.dump(scores, f, indent=4)


def get_choice(limit):
    while True:
        choice = input(f"Enter choice (1-{limit}): ").strip()
        if choice.isdigit() and 1 <= int(choice) <= limit:
            return int(choice) - 1
        print(f"Please enter a number between 1 and {limit}")


def choose_category(questions):
    categories = sorted(set(q["category"] for q in questions))

    print("\nChoose a category:")
    for i, name in enumerate(categories, start=1):
        print(f"  {i}. {name}")
    print(f"  {len(categories) + 1}. All")

    choice = get_choice(len(categories) + 1)

    if choice == len(categories):
        return "All", questions

    name = categories[choice]
    return name, [q for q in questions if q["category"] == name]


def ask_question(number, q):
    print(f"\nQ{number}. {q['question']}")
    for i, option in enumerate(q["options"], start=1):
        print(f"  {i}. {option}")

    choice = get_choice(len(q["options"]))

    if choice == q["answer"]:
        print("Correct!")
        return True

    print(f"Wrong. The answer was: {q['options'][q['answer']]}")
    return False


def run_quiz(questions):
    count = min(TOTAL_QUESTIONS, len(questions))
    selected = random.sample(questions, count)
    score = 0

    for number, q in enumerate(selected, start=1):
        if ask_question(number, q):
            score += 1

    return score, count


def show_top_scores(scores):
    top = sorted(scores, key=lambda s: s["percentage"], reverse=True)[:3]
    print("\n--- Top 3 Scores ---")
    for rank, entry in enumerate(top, start=1):
        print(f"{rank}. {entry['name']} - {entry['score']}/{entry['total']} "
              f"({entry['percentage']:.0f}%) [{entry['category']}] {entry['date']}")


def main():
    questions = load_questions()
    if not questions:
        print("No valid questions to ask.")
        return

    name = input("Enter your name: ").strip() or "Player"

    while True:
        category, pool = choose_category(questions)
        score, total = run_quiz(pool)
        percentage = score / total * 100

        print(f"\n{name}, you scored {score}/{total} ({percentage:.0f}%)")

        scores = load_scores()
        scores.append({
            "name": name,
            "category": category,
            "score": score,
            "total": total,
            "percentage": percentage,
            "date": datetime.now().strftime("%Y-%m-%d")
        })
        save_scores(scores)
        show_top_scores(scores)

        again = input("\nPlay again? (y/n): ").strip().lower()
        if again != "y":
            print("Thanks for playing!")
            break


if __name__ == "__main__":
    main()
