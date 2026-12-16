
# Formative Quiz Program Documentation

## 1. Introduction

The purpose of this program is to create a multiple-choice quiz where users can answer questions and receive a final score.

The program loads questions from a text file, shuffles the answer options, checks the user's answers and saves their final score.

## 2. Importing the random module

```python
import random
```

The random module is imported to allow the program to shuffle the answer options. This means the correct answer appears in a different position each time.

## 3. Loading questions

```python
def load_questions():
    questions = {}
    try:
        with open("questions.txt", "r") as file:
            for line in file:
                line = line.strip()
                if line == "":
                    continue
                parts = line.split("|")
                questions[parts[0]] = parts[1:]
```

This function reads the questions from `questions.txt` and stores them in a dictionary. Each question is stored alongside its answer options. Error handling is also included in case the questions file cannot be found.

## 4. Getting the user's answer

```python
def get_choice(num_options):
    while True:
        try:
            choice = int(input(f"Your answer (1-{num_options}): "))
            if 1 <= choice <= num_options:
                return choice - 1
        except ValueError:
            print("That's not a number, try again.")
```

This function asks the user to select an answer using a number. A loop ensures the user enters a valid choice, while error handling prevents the program from crashing if they enter something that is not a number.

## 5. Asking questions

```python
def ask_question(number, text, options):
    answer = options[0]
    shuffled = options[:]
    random.shuffle(shuffled)
```

This function displays each question and its possible answers. The answer options are copied and shuffled into a random order. The user's selection is then checked against the correct answer.

The function returns `True` if the answer is correct and `False` if it is incorrect.

## 6. Running the quiz

```python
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
```

This is the main section of the program. It loads the questions, welcomes the user and asks for their name.

A `for` loop works through each question, while the score increases by one every time the user answers correctly. The program also checks that questions have loaded before starting the quiz.

## 7. Saving the score

```python
with open("scores.txt", "w") as scores:
    scores.write(f"{name}: {score}")
    print(f"\n{name}, your score: {score}/{len(questions)} has been saved!")
```

Once the quiz is complete, the user's name and final score are written to `scores.txt`. The program also displays the final result on screen.

## 8. Conclusion

Overall, this program uses several Python programming concepts, including functions, dictionaries, lists, loops, selection statements and file handling.

These concepts work together to create an interactive quiz that can load questions, check answers and save the user's results.
