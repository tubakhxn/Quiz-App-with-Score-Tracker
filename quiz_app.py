# quiz_app.py

from questions import questions

def get_user_choice():
    """Prompt user for a valid answer choice (A, B, C, D)."""
    while True:
        choice = input("Your answer (A, B, C, D): ").strip().upper()
        if choice in ['A', 'B', 'C', 'D']:
            return choice
        print("Invalid input. Please enter A, B, C, or D.")

def run_quiz():
    print("\nWelcome to the Quiz App!\n")
    score = 0
    total = len(questions)
    for idx, q in enumerate(questions, 1):
        print(f"Question {idx}: {q['question']}")
        for option in q['options']:
            print(option)
        user_choice = get_user_choice()
        if user_choice == q['answer']:
            print("Correct!\n")
            score += 1
        else:
            correct_option = q['answer']
            correct_text = next(opt for opt in q['options'] if opt.startswith(correct_option))
            print(f"Wrong! The correct answer is {correct_text}.\n")
        print(f"Current Score: {score}/{idx}\n")
    print("Quiz Complete!")
    print(f"Your final score: {score}/{total}")

def main():
    run_quiz()

if __name__ == "__main__":
    main()
