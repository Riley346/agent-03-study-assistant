# ==========================================================
# PROJECT 03: STUDY ASSISTANT AGENT
# Python 3.14.11
# ==========================================================

import json
import re

from pathlib import Path
from datetime import datetime


# ==========================================================
# PART 1: PROJECT CONFIGURATION
# ==========================================================

BASE_DIR = Path(__file__).resolve().parent

DATA_FILE = BASE_DIR / "study_data.json"

EXPORT_DIR = BASE_DIR / "exports"


# ==========================================================
# PART 2: DATA STORAGE
# ==========================================================

def load_data():

    if not DATA_FILE.exists():

        return {"subjects": {}}

    try:

        with open(DATA_FILE, "r", encoding="utf-8") as file:

            data = json.load(file)

        if not isinstance(data, dict):
            return {"subjects": {}}

        if not isinstance(data.get("subjects"), dict):
            return {"subjects": {}}

        return data

    except (json.JSONDecodeError, OSError):

        print("\nWarning: Study data could not be read.")

        return {"subjects": {}}


def save_data(data):

    with open(DATA_FILE, "w", encoding="utf-8") as file:

        json.dump(
            data,
            file,
            indent=4,
            ensure_ascii=False
        )


def create_subject_record():

    return {
        "notes": [],
        "flashcards": [],
        "quiz": [],
        "stats": {
            "quizzes_taken": 0,
            "questions_answered": 0,
            "correct_answers": 0,
            "flashcards_practiced": 0,
            "flashcards_known": 0
        }
    }


# ==========================================================
# PART 3: WELCOME AND DISPLAY FUNCTIONS
# ==========================================================

def show_welcome():

    print("\n" + "=" * 55)

    print("             STUDY ASSISTANT AGENT")

    print("=" * 55)

    print("\nWelcome! Your personal study workspace is ready.")

    print("\nYou can use me to:")

    print("1. Organize your subjects")
    print("2. Save study notes")
    print("3. Create flashcards")
    print("4. Practice flashcards")
    print("5. Create quizzes")
    print("6. Take quizzes")
    print("7. Track your study progress")
    print("8. Export study materials")

    print("\nType 'help' to see all commands.")

    print("=" * 55)


def show_menu():

    print("\n========== MAIN MENU ==========")

    print("1. Add a subject")
    print("2. View subjects")
    print("3. Add study notes")
    print("4. View study notes")
    print("5. Create flashcards")
    print("6. Practice flashcards")
    print("7. Create quiz questions")
    print("8. Take a quiz")
    print("9. View study progress")
    print("10. Export study materials")
    print("11. Help")
    print("12. Exit")

    print("=" * 32)


# ==========================================================
# PART 4: SUBJECT MANAGEMENT
# ==========================================================

def add_subject(data):

    subject = input(
        "\nEnter the subject name: "
    ).strip()

    if not subject:

        print("\nSubject name cannot be empty.")

        return

    subjects = data["subjects"]

    if subject.lower() in [
        name.lower() for name in subjects
    ]:

        print("\nThis subject already exists.")

        return

    subjects[subject] = create_subject_record()

    save_data(data)

    print(f"\nSubject '{subject}' added successfully!")


def get_subject(data):

    subjects = data["subjects"]

    if not subjects:

        print("\nNo subjects found.")

        print("Add a subject first.")

        return None

    print("\nAvailable subjects:")

    subject_names = list(subjects.keys())

    for number, name in enumerate(
        subject_names,
        start=1
    ):

        print(f"{number}. {name}")

    selected = input(
        "\nEnter the subject name or number: "
    ).strip()

    if selected.isdigit():

        index = int(selected) - 1

        if 0 <= index < len(subject_names):

            return subject_names[index]

    for name in subject_names:

        if name.lower() == selected.lower():

            return name

    print("\nSubject not found.")

    return None


def view_subjects(data):

    subjects = data["subjects"]

    if not subjects:

        print("\nYou haven't added any subjects yet.")

        return

    print("\n========== YOUR SUBJECTS ==========")

    for number, (name, details) in enumerate(
        subjects.items(),
        start=1
    ):

        print(f"\n{number}. {name}")

        print(f"   Notes: {len(details['notes'])}")

        print(
            f"   Flashcards: {len(details['flashcards'])}"
        )

        print(f"   Quiz questions: {len(details['quiz'])}")


# ==========================================================
# PART 5: STUDY NOTES
# ==========================================================

def add_notes(data):

    subject = get_subject(data)

    if subject is None:
        return

    print("\nEnter your study note.")

    print("Press Enter on an empty line when finished.")

    lines = []

    while True:

        line = input()

        if not line.strip():
            break

        lines.append(line)

    note_content = "\n".join(lines).strip()

    if not note_content:

        print("\nEmpty notes cannot be saved.")

        return

    note = {

        "content": note_content,

        "created_at": datetime.now().strftime(
            "%Y-%m-%d %H:%M:%S"
        )

    }

    data["subjects"][subject]["notes"].append(note)

    save_data(data)

    print("\nYour study notes have been saved!")


def view_notes(data):

    subject = get_subject(data)

    if subject is None:
        return

    notes = data["subjects"][subject]["notes"]

    if not notes:

        print("\nNo notes available for this subject.")

        return

    print(f"\n========== {subject.upper()} NOTES ==========")

    for number, note in enumerate(
        notes,
        start=1
    ):

        print(f"\nNOTE {number}")

        print("Created:", note["created_at"])

        print("-" * 40)

        print(note["content"])

        print("-" * 40)


# ==========================================================
# PART 6: FLASHCARD CREATION
# ==========================================================

def create_flashcard(data):

    subject = get_subject(data)

    if subject is None:
        return

    print("\n========== CREATE FLASHCARD ==========")

    question = input(
        "\nEnter your flashcard question: "
    ).strip()

    if not question:

        print("\nQuestion cannot be empty.")

        return

    answer = input(
        "\nEnter the correct answer: "
    ).strip()

    if not answer:

        print("\nAnswer cannot be empty.")

        return

    flashcard = {

        "question": question,

        "answer": answer,

        "created_at": datetime.now().strftime(
            "%Y-%m-%d %H:%M:%S"
        )

    }

    data["subjects"][subject]["flashcards"].append(
        flashcard
    )

    save_data(data)

    print("\nFlashcard created successfully!")


# ==========================================================
# PART 7: FLASHCARD PRACTICE
# ==========================================================

def practice_flashcards(data):

    subject = get_subject(data)

    if subject is None:
        return

    flashcards = data["subjects"][subject]["flashcards"]

    if not flashcards:

        print("\nNo flashcards available.")

        print("Create flashcards first.")

        return

    print("\n========== FLASHCARD PRACTICE ==========")

    print(f"Subject: {subject}")

    known = 0

    practiced = 0

    for number, card in enumerate(
        flashcards,
        start=1
    ):

        print("\n" + "-" * 45)

        print(f"FLASHCARD {number}/{len(flashcards)}")

        print("\nQuestion:")

        print(card["question"])

        input("\nPress Enter to reveal the answer...")

        print("\nCorrect answer:")

        print(card["answer"])

        while True:

            result = input(
                "\nDid you know the answer? (y/n): "
            ).strip().lower()

            if result in ["y", "n"]:
                break

            print("Please enter y or n.")

        practiced += 1

        if result == "y":

            known += 1

    stats = data["subjects"][subject]["stats"]

    stats["flashcards_practiced"] += practiced

    stats["flashcards_known"] += known

    save_data(data)

    print("\n========== PRACTICE RESULTS ==========")

    print("Cards practiced:", practiced)

    print("Cards you knew:", known)

    print("Cards to review:", practiced - known)


# ==========================================================
# PART 8: QUIZ CREATION
# ==========================================================

def create_quiz_question(data):

    subject = get_subject(data)

    if subject is None:
        return

    print("\n========== CREATE QUIZ QUESTION ==========")

    question = input(
        "\nEnter your question: "
    ).strip()

    if not question:

        print("\nQuestion cannot be empty.")

        return

    options = []

    print("\nEnter four answer options.")

    for letter in ["A", "B", "C", "D"]:

        option = input(
            f"Option {letter}: "
        ).strip()

        if not option:

            print("\nOptions cannot be empty.")

            return

        options.append({

            "letter": letter,

            "text": option

        })

    correct_answer = input(
        "\nEnter the correct option (A/B/C/D): "
    ).strip().upper()

    if correct_answer not in ["A", "B", "C", "D"]:

        print("\nInvalid correct answer.")

        return

    explanation = input(
        "\nEnter a short explanation (optional): "
    ).strip()

    quiz_question = {

        "question": question,

        "options": options,

        "answer": correct_answer,

        "explanation": explanation

    }

    data["subjects"][subject]["quiz"].append(
        quiz_question
    )

    save_data(data)

    print("\nQuiz question saved successfully!")


# ==========================================================
# PART 9: TAKING QUIZZES
# ==========================================================

def take_quiz(data):

    subject = get_subject(data)

    if subject is None:
        return

    questions = data["subjects"][subject]["quiz"]

    if not questions:

        print("\nNo quiz questions available.")

        print("Create quiz questions first.")

        return

    print("\n========== STUDY QUIZ ==========")

    print("Subject:", subject)

    score = 0

    total = len(questions)

    for number, item in enumerate(
        questions,
        start=1
    ):

        print("\n" + "-" * 45)

        print(f"QUESTION {number}/{total}")

        print("\n" + item["question"])

        for option in item["options"]:

            print(
                f"{option['letter']}. {option['text']}"
            )

        while True:

            answer = input(
                "\nYour answer (A/B/C/D): "
            ).strip().upper()

            if answer in ["A", "B", "C", "D"]:
                break

            print("Enter A, B, C or D.")

        if answer == item["answer"]:

            print("\nCorrect answer!")

            score += 1

        else:

            print("\nIncorrect answer.")

            print(
                "Correct option:",
                item["answer"]
            )

        if item["explanation"]:

            print(
                "Explanation:",
                item["explanation"]
            )

    percentage = (score / total) * 100

    stats = data["subjects"][subject]["stats"]

    stats["quizzes_taken"] += 1

    stats["questions_answered"] += total

    stats["correct_answers"] += score

    save_data(data)

    print("\n========== QUIZ RESULTS ==========")

    print("Subject:", subject)

    print("Total questions:", total)

    print("Correct answers:", score)

    print("Incorrect answers:", total - score)

    print(f"Your score: {percentage:.1f}%")

    if percentage == 100:

        print("Excellent! All answers were correct.")

    elif percentage >= 70:

        print("Good work! Keep practising.")

    elif percentage >= 50:

        print("You're making progress. Revise your notes.")

    else:

        print("Spend more time reviewing this subject.")


# ==========================================================
# PART 10: STUDY PROGRESS DASHBOARD
# ==========================================================

def show_progress(data):

    subjects = data["subjects"]

    if not subjects:

        print("\nNo study progress available yet.")

        return

    print("\n========== STUDY PROGRESS ==========")

    total_notes = 0

    total_flashcards = 0

    total_quizzes = 0

    total_questions = 0

    total_correct = 0

    total_practiced = 0

    total_known = 0

    for name, details in subjects.items():

        stats = details["stats"]

        total_notes += len(details["notes"])

        total_flashcards += len(details["flashcards"])

        total_quizzes += stats["quizzes_taken"]

        total_questions += stats["questions_answered"]

        total_correct += stats["correct_answers"]

        total_practiced += stats["flashcards_practiced"]

        total_known += stats["flashcards_known"]

        print(f"\nSubject: {name}")

        print("Notes:", len(details["notes"]))

        print("Flashcards:", len(details["flashcards"]))

        print("Quiz questions created:", len(details["quiz"]))

        print("Quizzes taken:", stats["quizzes_taken"])

        print("Questions answered:", stats["questions_answered"])

        print("Correct answers:", stats["correct_answers"])

    print("\n========== OVERALL STATISTICS ==========")

    print("Total subjects:", len(subjects))

    print("Total notes:", total_notes)

    print("Total flashcards:", total_flashcards)

    print("Total quizzes taken:", total_quizzes)

    print("Total questions answered:", total_questions)

    print("Total correct answers:", total_correct)

    if total_questions:

        accuracy = (
            total_correct / total_questions
        ) * 100

        print(f"Overall quiz accuracy: {accuracy:.1f}%")

    if total_practiced:

        flashcard_accuracy = (
            total_known / total_practiced
        ) * 100

        print(
            f"Flashcard known rate: {flashcard_accuracy:.1f}%"
        )


# ==========================================================
# PART 11: EXPORT STUDY MATERIALS
# ==========================================================

def export_materials(data):

    subject = get_subject(data)

    if subject is None:
        return

    details = data["subjects"][subject]

    EXPORT_DIR.mkdir(
        parents=True,
        exist_ok=True
    )

    safe_name = re.sub(
        r"[^a-zA-Z0-9]+",
        "_",
        subject
    ).strip("_").lower()

    timestamp = datetime.now().strftime(
        "%Y%m%d_%H%M%S"
    )

    filename = (
        f"{safe_name}_study_material_{timestamp}.md"
    )

    export_path = EXPORT_DIR / filename

    report = []

    report.append(f"# Study Materials: {subject}")

    report.append(
        "\nGenerated: "
        + datetime.now().strftime("%d %B %Y, %I:%M %p")
    )

    report.append("\n## Study Notes")

    if details["notes"]:

        for number, note in enumerate(
            details["notes"],
            start=1
        ):

            report.append(f"\n### Note {number}")

            report.append(note["content"])

    else:

        report.append("\nNo notes available.")

    report.append("\n## Flashcards")

    if details["flashcards"]:

        for number, card in enumerate(
            details["flashcards"],
            start=1
        ):

            report.append(f"\n### Flashcard {number}")

            report.append("**Question:** " + card["question"])

            report.append("**Answer:** " + card["answer"])

    else:

        report.append("\nNo flashcards available.")

    report.append("\n## Quiz Questions")

    if details["quiz"]:

        for number, item in enumerate(
            details["quiz"],
            start=1
        ):

            report.append(
                f"\n### Question {number}"
            )

            report.append(item["question"])

            for option in item["options"]:

                report.append(
                    f"- {option['letter']}. {option['text']}"
                )

            report.append(
                "\nCorrect answer: " + item["answer"]
            )

            if item["explanation"]:

                report.append(
                    "Explanation: " + item["explanation"]
                )

    else:

        report.append("\nNo quiz questions available.")

    with open(
        export_path,
        "w",
        encoding="utf-8"
    ) as file:

        file.write("\n".join(report))

    print("\nStudy materials exported successfully!")

    print("\nFile location:")

    print(export_path)


# ==========================================================
# PART 12: MAIN APPLICATION
# ==========================================================

def main():

    data = load_data()

    show_welcome()

    while True:

        show_menu()

        choice = input("\nSelect an option (1-12): ").strip()
        
        if choice == "1":

            add_subject(data)

        elif choice == "2":

            view_subjects(data)

        elif choice == "3":

            add_notes(data)

        elif choice == "4":

            view_notes(data)

        elif choice == "5":

            create_flashcard(data)

        elif choice == "6":

            practice_flashcards(data)

        elif choice == "7":

            create_quiz_question(data)

        elif choice == "8":

            take_quiz(data)

        elif choice == "9":

            show_progress(data)

        elif choice == "10":

            export_materials(data)

        elif choice == "11":

            show_menu()

        elif choice == "12":

            print("\nThank you for using Study Assistant Agent!")

            print("Your study data has been saved.")

            break

        else:

            print("\nInvalid selection.")

            print("Please choose a number between 1 and 12.")


# ==========================================================
# START THE APPLICATION
# ==========================================================

if __name__ == "__main__":

    main()  