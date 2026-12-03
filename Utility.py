import random
import requests
import html
answers = []

def Start():
    """Starts the connections, checks if the connection worked and returns the data"""
    url = "https://opentdb.com/api.php?amount=10"
    data = requests.get(url)
    
    if data.status_code == 200:
        print("Request successful!")
        data = data.json()
        questions = data["results"]
        questions = random.sample(questions, 5)
        return questions
    else:
        return

def get_questions(questions):
    """Gets the question from the URL given"""
    print("Retrieving trivia questions...")

    answers = questions["incorrect_answers"]
    answers.append(questions["correct_answer"])

    random.shuffle(answers)

    return answers

def Play(questions):
    score = 0
    """The main gameplay loop that uses get_questions to get the questions and use them in the main game loop. """
    for i, question in enumerate(questions):
        answers = get_questions(question)

        print(f"\nQuestion {i + 1} of 5")
        print(f"Category: {question['category']}")
        print(f"Difficulty: {question['difficulty']}")

        print(f"\n{html.unescape(question['question'])}")

        for x, answer in enumerate(answers):
            print(f"{x + 1}. {answer}")

        number = input("\nEnter your answer (1-4): ")

        if number.isdigit() and 1 <= int(number) <= len(answers):
            if answers[int(number) - 1] == question["correct_answer"]:
                print("Correct!")
                score += 1
            else:
                print("Incorrect!")
                print(f"The correct answer was {answer}")
        else:
            print("Invalid answer!")

        print(f"Current Score: {score}/{i + 1}")

    return score
def end(score):
    """The ending screen that shows all the results from the Play() functions"""
    incorect = (5 - score)
    percentage = (score / 5 * 100)
    print(f"Total Questions: 5")
    print(f"correct answers: {score}")
    print(f"Incorrect Answers: {incorect}")
    print(f"Percentage Score: {percentage}")
    print("THANK YOU FOR PLAYING TRIVIA CHALLANGE!")
    print("=======================================")
def Main():
    print("""
======================================== 
            TRIVIA CHALLENGE 
========================================
""")
    questions = Start()
    score = Play(questions)
    print("""
======================================== 
          FINAL RESULTS 
========================================
""")
    end(score)
if __name__ == "__main__": 
    Main() 