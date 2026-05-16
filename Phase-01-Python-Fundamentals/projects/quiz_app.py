def run_quiz():
    questions = [
        {
            "prompt": "What is the correct file extension for Python files?",
            "options": ["A. .pt", "B. .py", "C. .pyt", "D. .pw"],
            "answer": "B"
        },
        {
            "prompt": "Which keyword is used to create a function in Python?",
            "options": ["A. function", "B. fun", "C. def", "D. define"],
            "answer": "C"
        },
        {
            "prompt": "How do you insert COMMENTS in Python code?",
            "options": ["A. //", "B. /* */", "C. #", "D. --"],
            "answer": "C"
        },
        {
            "prompt": "Which of the following is an immutable data type in Python?",
            "options": ["A. List", "B. Dictionary", "C. Set", "D. Tuple"],
            "answer": "D"
        }
    ]

    score = 0
    print("--- 🐍 Python Basics Quiz ---")
    print("Type the letter of your answer (A, B, C, or D)\n")

    for i, q in enumerate(questions):
        print(f"Question {i+1}: {q['prompt']}")
        for option in q['options']:
            print(option)
        
        user_answer = input("Your answer: ").strip().upper()

        if user_answer == q['answer']:
            print("✅ Correct!\n")
            score += 1
        else:
            print(f"❌ Wrong! The correct answer was {q['answer']}.\n")

    print(f"--- Quiz Finished! ---")
    print(f"Your final score is: {score}/{len(questions)}")
    
    percentage = (score / len(questions)) * 100
    if percentage == 100:
        print("Excellent! You're ready for Phase 2!")
    elif percentage >= 70:
        print("Great job! Keep practicing.")
    else:
        print("Keep studying Phase 1 fundamentals!")

if __name__ == "__main__":
    run_quiz()
