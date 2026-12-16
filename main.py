# Formative quiz program

import random  # lets us use random.shuffle to mix up the answer options

def load_questions():  # defines a subroutine that reads the questions from the file
    questions = {}  # empty dictionary that will hold every question
    try:  # try the file code, so a missing file doesn't crash the program
        with open("questions.txt", "r") as file:
            for line in file:
                line = line.strip()
                if line == "":
                    continue
                parts = line.split("|")
                questions[parts[0]] = parts[1:]  # key is the question text, value is answer + wrong options
            file.close()
    except FileNotFoundError:  # runs only if questions.txt doesn't exist
        print("Could not find questions.txt. Make sure it is in the same folder as the program.")
    return questions

def get_choice(num_options):
    while True:  # loop forever until we reach a return statement
        try:
            choice = int(input(f"Your answer (1-{num_options}): "))  # ask for input and convert it to an integer
            if 1 <= choice <= num_options:  # check the number is within the range of options
                return choice - 1  # convert list index
            print(f"Please enter a number between 1 and {num_options}.")
        except ValueError:
            print("That's not a number, try again.")


def ask_question(number, text, options):
    answer = options[0]
    shuffled = options[:]  # [:] makes a copy so the original list isn't changed
    random.shuffle(shuffled)  # mix up the order of the options

    print(f"\nQuestion {number}: {text}")
    for i, option in enumerate(shuffled, start=1):
        print(f"  {i}. {option}")  # display each option with its number

    chosen = shuffled[get_choice(len(shuffled))]

    if chosen == answer:
        print("Correct!")
        return True
    else:
        print(f"Wrong. The answer was: {answer}")
        return False  # tell the caller the answer was wrong

questions = load_questions()
print("Welcome to the quiz!")
name = input("Please enter your name: ")

if len(questions) == 0:
    print("No questions loaded, so the quiz can't start.")
else:
    score = 0
    for number, (text, options) in enumerate(questions.items(), start=1):
        if ask_question(number, text, options):
            score += 1
    try:
        with open("scores.txt", "w") as scores:
            scores.write(f"{name}: {score}")
            scores.close()
            print(f"\n{name}, your score: {score}/{len(questions)} has been saved!")
    except FileNotFoundError:  # runs only if scores.txt doesn't exist
            print("Could not find scores.txt. Make sure it is in the same folder as the program.")