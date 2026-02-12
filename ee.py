import tkinter as tk
import random


root = tk.Tk()
root.title("Rock Paper Scissors")
root.geometry("400x400")
root.resizable(False, False)


choices = ["Rock", "Paper", "Scissors"]


def play(user_choice):
    computer_choice = random.choice(choices)
    result = ""

    if user_choice == computer_choice:
        result = "It's a Tie!"
    elif (
        (user_choice == "Rock" and computer_choice == "Scissors") or
        (user_choice == "Paper" and computer_choice == "Rock") or
        (user_choice == "Scissors" and computer_choice == "Paper")
    ):
        result = "You Win!"
    else:
        result = "Computer Wins!"

    user_label.config(text=f"Your Choice: {user_choice}")
    computer_label.config(text=f"Computer Choice: {computer_choice}")
    result_label.config(text=result)


title_label = tk.Label(
    root,
    text="Rock Paper Scissors",
    font=("Arial", 18, "bold")
)
title_label.pack(pady=20)


user_label = tk.Label(root, text="Your Choice: ", font=("Arial", 12))
user_label.pack(pady=5)

computer_label = tk.Label(root, text="Computer Choice: ", font=("Arial", 12))
computer_label.pack(pady=5)

result_label = tk.Label(root, text="", font=("Arial", 14, "bold"))
result_label.pack(pady=20)


button_frame = tk.Frame(root)
button_frame.pack(pady=20)

rock_btn = tk.Button(
    button_frame, text="Rock", width=10,
    command=lambda: play("Rock")
)
rock_btn.grid(row=0, column=0, padx=5)

paper_btn = tk.Button(
    button_frame, text="Paper", width=10,
    command=lambda: play("Paper")
)
paper_btn.grid(row=0, column=1, padx=5)

scissors_btn = tk.Button(
    button_frame, text="Scissors", width=10,
    command=lambda: play("Scissors")
)
scissors_btn.grid(row=0, column=2, padx=5)


exit_btn = tk.Button(root, text="Exit", command=root.destroy)
exit_btn.pack(pady=10)

root.mainloop()
