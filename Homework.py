import tkinter as tk
import random

# ---------- Window Setup ----------
root = tk.Tk()
root.title("Length Converter App")   # given title
root.geometry("400x400")

# ---------- Choices ----------
choices = ["Rock", "Paper", "Scissors"]

# ---------- Result Function ----------
def play(user_choice):
    computer_choice = random.choice(choices)

    result_label.config(
        text=f"You chose: {user_choice}\nComputer chose: {computer_choice}"
    )

    # Rules
    if user_choice == computer_choice:
        winner = "It's a Tie!"
    elif (
        (user_choice == "Rock" and computer_choice == "Scissors") or
        (user_choice == "Paper" and computer_choice == "Rock") or
        (user_choice == "Scissors" and computer_choice == "Paper")
    ):
        winner = "You Win!"
    else:
        winner = "Computer Wins!"

    winner_label.config(text=winner)

# ---------- Heading ----------
title_label = tk.Label(root, text="Rock Paper Scissors Game",
                       font=("Arial", 16, "bold"))
title_label.pack(pady=20)

# ---------- Buttons ----------
rock_btn = tk.Button(root, text="Rock", width=12,
                     command=lambda: play("Rock"))
rock_btn.pack(pady=5)

paper_btn = tk.Button(root, text="Paper", width=12,
                      command=lambda: play("Paper"))
paper_btn.pack(pady=5)

scissors_btn = tk.Button(root, text="Scissors", width=12,
                         command=lambda: play("Scissors"))
scissors_btn.pack(pady=5)

# ---------- Result Labels ----------
result_label = tk.Label(root, text="", font=("Arial", 12))
result_label.pack(pady=20)

winner_label = tk.Label(root, text="", font=("Arial", 14, "bold"))
winner_label.pack()

# ---------- Run Window ----------
root.mainloop()
