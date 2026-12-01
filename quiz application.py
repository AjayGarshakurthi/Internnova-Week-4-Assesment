
import random

# List of quiz questions
questions = [
    {
        "question": "Which language is used for Python programming?",
        "options": ["A. Java", "B. Python", "C. C++", "D. HTML"],
        "answer": "B"
    },
    {
        "question": "Which function is used to display output in Python?",
        "options": ["A. input()", "B. print()", "C. display()", "D. show()"],
        "answer": "B"
    },
    {
        "question": "Which data type is used to store True or False?",
        "options": ["A. Integer", "B. String", "C. Boolean", "D. Float"],
        "answer": "C"
    },
    {
        "question": "Which symbol is used for comments in Python?",
        "options": ["A. //", "B. #", "C. /*", "D. &"],
        "answer": "B"
    },
    {
        "question": "Which keyword is used to define a function?",
        "options": ["A. function", "B. define", "C. def", "D. fun"],
        "answer": "C"
    },
    {
        "question": "Which method adds an element to a list?",
        "options": ["A. add()", "B. append()", "C. insertEnd()", "D. push()"],
        "answer": "B"
    },
    {
        "question": "Which loop is used to iterate over a sequence?",
        "options": ["A. if", "B. for", "C. switch", "D. try"],
        "answer": "B"
    },
    {
        "question": "Which operator is used for exponentiation?",
        "options": ["A. *", "B. //", "C. **", "D. %"],
        "answer": "C"
    },
    {
        "question": "Which mode is used to append data to a file?",
        "options": ["A. r", "B. w", "C. a", "D. x"],
        "answer": "C"
    },
    {
        "question": "Which block is used to handle exceptions?",
        "options": ["A. if", "B. try-except", "C. for", "D. def"],
        "answer": "B"
    }
]


# Function to display quiz questions
def start_quiz():

    score = 0
    total_questions = len(questions)

    # Randomize question order
    quiz_questions = questions.copy()
    random.shuffle(quiz_questions)

    print("\n========== PYTHON QUIZ ==========")
    print("Answer the following questions.")
    print("Enter A, B, C, or D.\n")

    # Loop through all questions
    for i, q in enumerate(quiz_questions, start=1):

        print("\nQuestion", i, ":", q["question"])

        for option in q["options"]:
            print(option)

        # Accept and validate user answer
        while True:
            answer = input("Enter your answer: ").strip().upper()

            if answer in ["A", "B", "C", "D"]:
                break
            else:
                print("Invalid input! Please enter A, B, C, or D.")

        # Check the answer
        if answer == q["answer"]:
            print("Correct Answer!")
            score += 1

        else:
            print("Wrong Answer!")
            print("Correct Answer:", q["answer"])

    # Calculate result
    percentage = (score / total_questions) * 100

    print("\n========== QUIZ RESULT ==========")
    print("Total Questions:", total_questions)
    print("Correct Answers:", score)
    print("Wrong Answers:", total_questions - score)
    print("Final Score:", score, "/", total_questions)
    print("Percentage:", round(percentage, 2), "%")

    if percentage >= 80:
        print("Excellent Performance!")
    elif percentage >= 50:
        print("Good Performance!")
    else:
        print("Keep Practicing!")

    # Save result in a file
    try:
        with open("quiz_results.txt", "a") as file:
            file.write(
                f"Score: {score}/{total_questions}, "
                f"Percentage: {percentage:.2f}%\n"
            )

        print("\nQuiz result saved successfully!")

    except OSError:
        print("Unable to save quiz result.")


# Main function
def main():

    while True:

        print("\n========== QUIZ APPLICATION ==========")
        print("1. Start Quiz")
        print("2. View Previous Results")
        print("3. Exit")

        try:
            choice = int(input("Enter your choice: "))

            if choice == 1:
                start_quiz()

            elif choice == 2:

                try:
                    with open("quiz_results.txt", "r") as file:
                        print("\nPrevious Quiz Results:")
                        print(file.read())

                except FileNotFoundError:
                    print("No previous quiz results found.")

            elif choice == 3:
                print("Thank you for using Quiz Application!")
                break

            else:
                print("Please select a valid option.")

        except ValueError:
            print("Invalid input! Enter a number.")

# Execute the program
if __name__ == "__main__":
    main()
