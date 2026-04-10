# list of Questions
# Store the answers
# Randomly pick Questions
# Ask the Question
# see if they are correct 
# keep track of the score
# tell the user their score

import random

questions = {
    "What is a keyword to define a function in Python?" : "def" ,
    "Which data type is used  to store True and False values?" : "boolean",
    "what is the correct file extension for a Python file?" : ".py",
    "Which symbol is used to comment in Python?" : "#",
    "What function is used to get an input from a user?" : "input",
    "How do you start a for loop in a python?" : "for",
    "What is the output of 2**3 in the Python?": "8",
    "What keyword is used to import a module in Python?" : "import",
    "What does the len() function return?" : "length",
    "What is the result of 10 // 3 in Python?" : "3"  
    }

def python_trivia_game():
    questions_list = list(questions.keys())
    total_question = 5
    score = 0

    selected_question = random.sample(questions_list, total_question)
    for idex , question in enumerate(selected_question):
        print(f"{idex + 1 }.{question}")
        user_answer = input("your answer: ").lower().strip() 
        correct_answer = questions[question]

        if user_answer in correct_answer.lower():
            print("correct! \n")
            score += 1
        else:
            print(f"wrong .The correct answer is:{correct_answer}.\n")
    

    print(f"Gameover! Your final score is:{score}/{total_question}")
python_trivia_game()