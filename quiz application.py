import random

questions = [
    {
        "question": "What is the capital of India?",
        "options": ["A. Mumbai", "B. Delhi", "C. Chennai", "D. Kolkata"],
        "answer": "B"
    },
    {
        "question": "Which language is used for Python programming?",
        "options": ["A. Java", "B. C++", "C. Python", "D. HTML"],
        "answer": "C"
    },
    {
        "question": "How many days are there in a week?",
        "options": ["A. 5", "B. 6", "C. 7", "D. 8"],
        "answer": "C"
    },
    {
        "question": "Which planet is known as the Red Planet?",
        "options": ["A. Earth", "B. Mars", "C. Venus", "D. Jupiter"],
        "answer": "B"
    },
    {
        "question": "What is 5 + 3?",
        "options": ["A. 6", "B. 7", "C. 8", "D. 9"],
        "answer": "C"
    }
]

random.shuffle(questions)

score = 0

print("===== Welcome to the Quiz Game =====")

for i, q in enumerate(questions, start=1):
    print(f"\nQuestion {i}: {q['question']}")

    for option in q["options"]:
        print(option)

    while True:
        try:
            user_answer = input("Enter your answer (A/B/C/D): ").strip().upper()

            if user_answer not in ["A", "B", "C", "D"]:
                raise ValueError("Please enter only A, B, C, or D.")

            break

        except ValueError as e:
            print("Error:", e)

    if user_answer == q["answer"]:
        print("Correct!")
        score += 1
    else:
        print(f"Wrong! Correct answer is {q['answer']}.")


print("\n===== Quiz Completed =====")
print(f"Your Score: {score}/{len(questions)}")

percentage = (score / len(questions)) * 100
print(f"Percentage: {percentage:.2f}%")

if percentage >= 80:
    print("Excellent!")
elif percentage >= 50:
    print("Good Job!")
else:
    print("Keep Practicing!")