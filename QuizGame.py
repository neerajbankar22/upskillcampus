"""
Quiz Game
---------
A command-line Python quiz game that reads questions from a JSON file,
presents them to the user, tracks their score, and displays a final
result with a performance summary.

Features:
- Loads quiz questions/answers from an external JSON file (easy to edit/extend)
- Supports multiple-choice questions
- Randomizes question order for replayability
- Tracks and displays the user's score and accuracy
- Handles invalid input gracefully
- Saves high scores to a local file (persisted between runs)
"""

import json
import random
import os

QUESTIONS_FILE = "questions.json"
SCORES_FILE = "high_scores.json"


def load_questions(filepath):
    """Load quiz questions from a JSON file."""
    if not os.path.exists(filepath):
        raise FileNotFoundError(f"Questions file '{filepath}' not found.")
    with open(filepath, "r", encoding="utf-8") as f:
        return json.load(f)


def load_high_scores():
    """Load high scores from file, returning an empty list if none exist."""
    if os.path.exists(SCORES_FILE):
        with open(SCORES_FILE, "r", encoding="utf-8") as f:
            return json.load(f)
    return []


def save_high_score(name, score, total):
    """Append a new score entry and persist it to disk (top 10, descending)."""
    scores = load_high_scores()
    scores.append({"name": name, "score": score, "total": total})
    scores.sort(key=lambda entry: entry["score"], reverse=True)
    with open(SCORES_FILE, "w", encoding="utf-8") as f:
        json.dump(scores[:10], f, indent=2)


def ask_question(question_data, index, total):
    """Display a single question, collect the answer, and return whether it was correct."""
    print(f"\nQuestion {index}/{total}: {question_data['question']}")
    options = question_data["options"]
    for i, option in enumerate(options, start=1):
        print(f"  {i}. {option}")

    while True:
        choice = input(f"Your answer (1-{len(options)}): ").strip()
        if choice.isdigit() and 1 <= int(choice) <= len(options):
            break
        print("Invalid input. Please enter a number from the list above.")

    selected_option = options[int(choice) - 1]
    correct = selected_option == question_data["answer"]

    if correct:
        print("Correct!")
    else:
        print(f"Incorrect. The correct answer was: {question_data['answer']}")

    return correct


def run_quiz(questions):
    """Run the full quiz and return the final score and total questions."""
    random.shuffle(questions)
    score = 0
    total = len(questions)
    for index, question_data in enumerate(questions, start=1):
        if ask_question(question_data, index, total):
            score += 1
    return score, total


def display_results(score, total):
    """Print a summary of the quiz results."""
    accuracy = (score / total) * 100 if total else 0
    print("\n" + "=" * 30)
    print("QUIZ COMPLETE")
    print("=" * 30)
    print(f"Score: {score}/{total}")
    print(f"Accuracy: {accuracy:.1f}%")

    if accuracy == 100:
        print("Perfect score! Excellent work.")
    elif accuracy >= 70:
        print("Great job!")
    elif accuracy >= 40:
        print("Not bad, keep practicing!")
    else:
        print("Keep studying and try again!")


def main():
    print("Welcome to the Python Quiz Game!\n")
    try:
        questions = load_questions(QUESTIONS_FILE)
    except FileNotFoundError as e:
        print(e)
        return

    player_name = input("Enter your name: ").strip() or "Player"
    score, total = run_quiz(questions)
    display_results(score, total)
    save_high_score(player_name, score, total)

    print("\nTop Scores:")
    for entry in load_high_scores()[:5]:
        print(f"  {entry['name']}: {entry['score']}/{entry['total']}")


if __name__ == "__main__":
    main()
