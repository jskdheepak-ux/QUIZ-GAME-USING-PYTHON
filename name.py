questions = [
    {
        "question": "Which language is used for web development?",
        "options": ["1. Python", "2. HTML", "3. C++", "4. Java"],
        "answer": 2
    },
    {
        "question": "What is the capital of India?",
        "options": ["1. Mumbai", "2. Delhi", "3. Chennai", "4. Kolkata"],
        "answer": 2
    },
    {
        "question": "Which planet is known as the Red Planet?",
        "options": ["1. Earth", "2. Mars", "3. Jupiter", "4. Venus"],
        "answer": 2
    }
]

score = 0

print("----- Welcome to Quiz Game -----")

for q in questions:
    print("\n" + q["question"])
    for opt in q["options"]:
        print(opt)
    choice = int(input("Enter your choice (1-4): "))

    if choice == q["answer"]:
        print("Correct Answer!")
        score += 1
    else:
        print("Wrong Answer! Correct option is", q["answer"])

print("\nQuiz Over!")
print("Your Final Score =", score, "out of", len(questions))
