# IFCS1 Formative Assignment

A small command-line multiple-choice quiz written in Python. It loads questions from a text file, shuffles the answer options for each question, checks your answers, and saves your final score.

## Requirements

- Python 3
- No third-party packages are required.

## Run the quiz

From the repository directory, run:

```bash
python3 main.py
```

Enter your name when prompted, then answer each question by entering the number of your choice. The program tells you whether each answer is correct and displays the correct answer when you get one wrong. At the end, it prints your score.

## Questions

Questions are stored in `questions.txt`, with one question per line. Separate the question and each answer option with a vertical bar (`|`):

```text
Question text|Correct answer|Wrong answer 1|Wrong answer 2|Wrong answer 3
```

The **first answer after the question is treated as correct**. The quiz shuffles all answer options before displaying them. Blank lines are ignored.

## Score file

After a completed quiz, the result is written to `scores.txt` in the format `name: score`. The file is overwritten each time a quiz finishes, so it contains only the latest result.

## Project files

- `main.py` — quiz logic and command-line interaction.
- `questions.txt` — quiz questions and answer options.
- `scores.txt` — most recently saved quiz result.