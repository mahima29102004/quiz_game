import tkinter as tk
from tkinter import messagebox

questions = [
    ("What is the capital of India?", "Delhi"),
    ("Who is the father of Python?", "Guido"),
    ("5 + 7 = ?", "12"),
    ("What is the largest planet?", "Jupiter")
]

score = 0
q_no = 0

def next_question():
    global q_no, score
    if q_no < len(questions):
        question_label.config(text=questions[q_no][0])
        answer_entry.delete(0, tk.END)
    else:
        messagebox.showinfo("Result", f"Your Score: {score}")
        root.quit()

def check_answer():
    global q_no, score
    answer = answer_entry.get()
    if answer.lower() == questions[q_no][1].lower():
        score += 1
    q_no += 1
    next_question()

root = tk.Tk()
root.title("Quiz Game")

question_label = tk.Label(root, text="")
question_label.pack()

answer_entry = tk.Entry(root)
answer_entry.pack()

submit_button = tk.Button(root, text="Submit", command=check_answer)
submit_button.pack()

next_question()
root.mainloop()