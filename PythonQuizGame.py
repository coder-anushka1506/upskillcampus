#Phase 1: Introduction
score = 0
questions_list = []

print("--- Welcome to the UCT python Quiz Game! ---")


# Phase 2: Reading the database
with open("questions.txt", "r") as file:
    for line in file:
        # Split the question and answer using the '|' symbol
        data = line.strip().split("|")
        questions_list.append({"question": data[0], "answer": data[1]})

# Phase 2: Running the Quiz
for item in questions_list:
    user_answer = input(f"{item['question']} ")
    
    if user_answer.lower() == item['answer'].lower():
        print("Correct! ✅")
        score += 1
    else:
        print(f"Wrong! ❌ The correct answer was {item['answer']}")

print(f"\n--- Quiz Over! Your final score is: {score}/{len(questions_list)} ---")


# Phase 3: Final Results & Feddback
total_questions = len(questions_list)
percentage = (score / total_questions) * 100

print("-" * 30)
print(f"FINAL SCORE: {score} out of {total_questions} ({percentage}%)")

# Performance messages
if percentage == 100:
    print("Perfect Score! You're a Python Pro! 🏆")
elif percentage >= 70:
    print("Great job! You really know your stuff. 🌟")
elif percentage >= 50:
    print("Not bad! A little more practice and you'll be there. 👍")
else:
    print("Keep practicing! Review the topics and try again. 📚")
print("-" * 30)