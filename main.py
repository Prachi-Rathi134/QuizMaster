
import tkinter as tk
from questions import questions

# Colors
BG = "#11101F"
CARD = "#211C36"
OPTION = "#29233F"
PURPLE = "#7545E8"
WHITE = "#FFFFFF"
LIGHT = "#B9ABD2"

# Main window
root = tk.Tk()
root.title("QuizMaster")
root.geometry("750x550")
root.configure(bg=BG)
root.resizable(False, False)

# Variables
difficulty = ""
score = 0
question_index = 0
selected_questions = []
answered = False


def clear_window():
    for widget in root.winfo_children():
        widget.destroy()


def welcome_screen():
    clear_window()

    tk.Label(
        root, text="QUIZMASTER",
        font=("Arial", 30, "bold"),
        bg=BG, fg=WHITE
    ).pack(pady=90)

    tk.Label(
        root, text="Test Your Knowledge!",
        font=("Arial", 16),
        bg=BG, fg=LIGHT
    ).pack(pady=10)

    tk.Button(
        root, text="START QUIZ",
        font=("Arial", 14, "bold"),
        bg=PURPLE, fg=WHITE,
        width=18, pady=12,
        command=difficulty_screen
    ).pack(pady=35)


def difficulty_screen():
    clear_window()

    tk.Label(
        root, text="Choose Your Difficulty",
        font=("Arial", 24, "bold"),
        bg=BG, fg=WHITE
    ).pack(pady=65)

    for level in ["Easy", "Medium", "Hard"]:
        tk.Button(
            root, text=level,
            font=("Arial", 14, "bold"),
            bg=PURPLE, fg=WHITE,
            width=18, pady=10,
            command=lambda selected=level: start_quiz(selected)
        ).pack(pady=12)


def start_quiz(level):
    global difficulty, score, question_index
    global selected_questions, answered

    difficulty = level
    score = 0
    question_index = 0
    selected_questions = questions[level]
    answered = False

    show_question()


def show_question():
    global answered
    answered = False

    clear_window()

    question = selected_questions[question_index]

    tk.Label(
        root,
        text=f"{difficulty} Level | Question {question_index + 1}/5",
        font=("Arial", 15, "bold"),
        bg=BG, fg=LIGHT
    ).pack(pady=25)

    tk.Label(
        root,
        text=question["question"],
        font=("Arial", 17, "bold"),
        bg=CARD, fg=WHITE,
        wraplength=620,
        width=48, height=3
    ).pack(pady=20)

    for option in question["options"]:
        tk.Button(
            root, text=option,
            font=("Arial", 12),
            bg=OPTION, fg=WHITE,
            width=40, pady=9,
            command=lambda selected=option: check_answer(selected)
        ).pack(pady=6)

    global feedback_label
    feedback_label = tk.Label(
        root, text="",
        font=("Arial", 12, "bold"),
        bg=BG, fg=WHITE
    )
    feedback_label.pack(pady=12)

    next_button = tk.Button(
        root, text="Next Question",
        font=("Arial", 12, "bold"),
        bg=PURPLE, fg=WHITE,
        width=18, pady=8,
        command=next_question,
        state="disabled"
    )
    next_button.pack(pady=5)

    global next_btn
    next_btn = next_button


def check_answer(selected):
    global score, answered

    if answered:
        return

    answered = True

    correct_answer = selected_questions[question_index]["answer"]

    if selected == correct_answer:
        score += 1
        feedback_label.config(
            text="Correct Answer!",
            fg="#55D68B"
        )
    else:
        feedback_label.config(
            text=f"Incorrect! Correct answer: {correct_answer}",
            fg="#FF6B81"
        )

    next_btn.config(state="normal")


def next_question():
    global question_index

    question_index += 1

    if question_index < len(selected_questions):
        show_question()
    else:
        result_screen()


def result_screen():
    clear_window()

    percentage = (score / len(selected_questions)) * 100

    tk.Label(
        root, text="QUIZ COMPLETED!",
        font=("Arial", 25, "bold"),
        bg=BG, fg=WHITE
    ).pack(pady=70)

    tk.Label(
        root, text=f"Your Score: {score}/5",
        font=("Arial", 22, "bold"),
        bg=BG, fg=WHITE
    ).pack(pady=15)

    tk.Label(
        root, text=f"Percentage: {percentage:.0f}%",
        font=("Arial", 17),
        bg=BG, fg=LIGHT
    ).pack(pady=10)

    tk.Button(
        root, text="PLAY AGAIN",
        font=("Arial", 13, "bold"),
        bg=PURPLE, fg=WHITE,
        width=18, pady=10,
        command=welcome_screen
    ).pack(pady=35)

    tk.Button(
        root, text="EXIT",
        font=("Arial", 12),
        bg=OPTION, fg=WHITE,
        width=18, pady=8,
        command=root.destroy
    ).pack()


welcome_screen()

root.mainloop()
