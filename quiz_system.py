# ==========================================
# QUIZ AND EXAMINATION SYSTEM
# ==========================================

import random
import time

# ------------------------------------------
# Python Basics Questions
# ------------------------------------------
python_questions = [

    ("Which keyword is used to define a function?",
     "func", "def", "function", "define", "B"),

    ("Which data type is immutable?",
     "List", "Dictionary", "Tuple", "Set", "C"),

    ("Which function takes user input?",
     "input()", "print()", "read()", "scan()", "A"),

    ("Which symbol is used for comments?",
     "//", "#", "$", "&", "B"),

    ("Which loop runs while condition is True?",
     "for", "while", "repeat", "foreach", "B")
]

# ------------------------------------------
# OOP Questions
# ------------------------------------------
oop_questions = [

    ("Which keyword is used to create a class?",
     "new", "object", "class", "define", "C"),

    ("Which concept allows code reuse?",
     "Polymorphism", "Inheritance",
     "Abstraction", "Encapsulation", "B"),

    ("Function inside a class is called?",
     "Method", "Object", "Variable", "Module", "A"),

    ("Object is an instance of?",
     "Class", "Function", "Loop", "Module", "A"),

    ("Data hiding is achieved using?",
     "Encapsulation", "Inheritance",
     "Looping", "Variables", "A")
]

# ------------------------------------------
# File Handling Questions
# ------------------------------------------
file_questions = [

    ("Which mode is used to read a file?",
     "w", "a", "r", "x", "C"),

    ("Which mode is used to write a file?",
     "r", "a", "w", "x", "C"),

    ("Which function closes a file?",
     "stop()", "close()", "end()", "finish()", "B"),

    ("Which mode appends data to a file?",
     "a", "r", "w", "x", "A"),

    ("open() function is used for?",
     "Opening Files", "Deleting Files",
     "Copying Files", "Renaming Files", "A")
]

# ------------------------------------------
# AIML Questions
# ------------------------------------------
aiml_questions = [

    ("What does AI stand for?",
     "Artificial Intelligence",
     "Automatic Internet",
     "Artificial Interface",
     "Advanced Intelligence",
     "A"),

    ("What does ML stand for?",
     "Machine Logic",
     "Machine Learning",
     "Memory Learning",
     "Modern Learning",
     "B"),

    ("Which programming language is most popular in AI and ML?",
     "Java", "C++", "Python", "HTML", "C"),

    ("What is a dataset?",
     "Collection of Data",
     "Software",
     "Programming Language",
     "Network",
     "A"),

    ("Which type of learning uses labeled data?",
     "Unsupervised",
     "Supervised",
     "Deep Learning",
     "Reinforcement",
     "B"),

    ("Which type of learning works without labels?",
     "Supervised",
     "Unsupervised",
     "Deep Learning",
     "Transfer Learning",
     "B"),

    ("What is the full form of NLP?",
     "Natural Language Processing",
     "Neural Language Program",
     "Natural Learning Process",
     "Network Language Processing",
     "A"),

    ("Which AI field helps computers understand images?",
     "NLP",
     "Data Science",
     "Computer Vision",
     "Robotics",
     "C"),

    ("Which library is commonly used in Machine Learning?",
     "Tkinter",
     "Scikit-Learn",
     "Turtle",
     "Pygame",
     "B"),

    ("Which of the following is an AI application?",
     "Chatbot",
     "Self Driving Car",
     "Recommendation System",
     "All of These",
     "D")
]
# ------------------------------------------
# Choose Quiz Category
# ------------------------------------------
def choose_category():

    print("\n========== QUIZ CATEGORIES ==========")
    print("1. Python Basics")
    print("2. OOP")
    print("3. File Handling")
    print("4. AIML Basics")

    choice = input("Enter Choice : ")

    if choice == "1":
        return python_questions

    elif choice == "2":
        return oop_questions

    elif choice == "3":
        return file_questions

    elif choice == "4":
        return aiml_questions

    else:
        print("Invalid Choice!")
        return choose_category()

# ------------------------------------------
# Display Question
# ------------------------------------------
def display_question(question, a, b, c, d, q_no):

    print("\n" + "=" * 50)
    print("Question", q_no)
    print(question)

    print("A.", a)
    print("B.", b)
    print("C.", c)
    print("D.", d)

# ------------------------------------------
# Validate Answer
# ------------------------------------------
def get_answer():

    while True:

        answer = input(
            "Enter Answer (A/B/C/D): "
        ).upper().strip()

        if answer in ["A", "B", "C", "D"]:
            return answer

        print("Invalid Input! Try Again.")

# ------------------------------------------
# Calculate Grade
# ------------------------------------------
def calculate_grade(percent):

    if percent >= 90:
        return "A+"

    elif percent >= 80:
        return "A"

    elif percent >= 70:
        return "B+"

    elif percent >= 60:
        return "B"

    elif percent >= 50:
        return "C"

    else:
        return "F"

# ------------------------------------------
# Show Wrong Answers
# ------------------------------------------
def show_wrong_answers(wrong_answers):

    if len(wrong_answers) == 0:
        print("\nExcellent! No Wrong Answers.")
        return

    print("\n====== WRONG ANSWERS REVIEW ======")

    for item in wrong_answers:

        print("\nQuestion :", item[0])
        print("Your Answer :", item[1])
        print("Correct Answer :", item[2])

# ------------------------------------------
# Show Final Report
# ------------------------------------------
def show_report(name, roll,
                score, total,
                percent, grade):

    print("\n" + "=" * 50)
    print("             RESULT REPORT")
    print("=" * 50)

    print("Student Name :", name)
    print("Roll Number  :", roll)
    print("Score        :", score, "/", total)
    print("Percentage   :", round(percent, 2), "%")
    print("Grade        :", grade)

    if percent >= 50:
        print("Result       : PASS")
    else:
        print("Result       : FAIL")

    print("=" * 50)

# ------------------------------------------
# Save Score In File
# ------------------------------------------
def save_score(name, score, total):

    file = open("leaderboard.txt", "a")

    file.write(
        f"{name} | {score}/{total}\n"
    )

    file.close()

# ------------------------------------------
# Display Leaderboard
# ------------------------------------------
def show_leaderboard():

    print("\n====== LEADERBOARD ======")

    try:

        file = open("leaderboard.txt", "r")

        for line in file:
            print(line.strip())

        file.close()

    except FileNotFoundError:

        print("No Leaderboard Data Found")

# ------------------------------------------
# Main Quiz Function
# ------------------------------------------
def evaluate_quiz():

    print("=" * 50)
    print("       QUIZ & EXAMINATION SYSTEM")
    print("=" * 50)

    name = input("Enter Student Name : ")
    roll = input("Enter Roll Number  : ")

    questions = choose_category()

    # Shuffle Questions Randomly
    random.shuffle(questions)

    score = 0
    wrong_answers = []

    q_no = 1

    for q in questions:

        question = q[0]
        a = q[1]
        b = q[2]
        c = q[3]
        d = q[4]
        correct = q[5]

        display_question(
            question, a, b, c, d, q_no
        )

        # Timer
        print("You have 10 seconds to answer.")

        start_time = time.time()

        answer = get_answer()

        end_time = time.time()

        if end_time - start_time > 10:

            print("Time Over!")
            wrong_answers.append(
                (question, answer, correct)
            )

        elif answer == correct:

            print("✓ Correct!")
            score += 1

        else:

            print("✗ Incorrect!")
            print("Correct Answer :", correct)

            wrong_answers.append(
                (question, answer, correct)
            )

        q_no += 1

    total_questions = len(questions)

    percent = (
        score / total_questions
    ) * 100

    grade = calculate_grade(percent)

    result = {
        "Name": name,
        "Roll": roll,
        "Score": score,
        "Percentage": percent,
        "Grade": grade
    }

    show_report(
        result["Name"],
        result["Roll"],
        result["Score"],
        total_questions,
        result["Percentage"],
        result["Grade"]
    )

    show_wrong_answers(wrong_answers)

    save_score(
        name,
        score,
        total_questions
    )

    show_leaderboard()

# ------------------------------------------
# Program Starts Here
# ------------------------------------------
evaluate_quiz()