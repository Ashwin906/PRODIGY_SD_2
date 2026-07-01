import tkinter as tk
from tkinter import messagebox
import random


class GuessingGame:
    def __init__(self):
        self.window = tk.Tk()
        self.window.title("Guessing Game")
        self.window.geometry("400x300")
        self.window.resizable(False, False)

        self.secret = random.randint(1, 100)
        self.attempts = 0
        self.game_over = False

        self._create_widgets()

    def _create_widgets(self):
        tk.Label(
            self.window,
            text="Guess the Number (1-100)",
            font=("Arial", 16, "bold"),
        ).pack(pady=20)

        tk.Label(
            self.window,
            text="Enter your guess:",
            font=("Arial", 12),
        ).pack()

        self.entry = tk.Entry(self.window, font=("Arial", 14), justify="center")
        self.entry.pack(pady=10)
        self.entry.bind("<Return>", lambda e: self.check_guess())
        self.entry.focus()

        self.check_btn = tk.Button(
            self.window,
            text="Check Guess",
            font=("Arial", 12),
            command=self.check_guess,
            width=12,
        )
        self.check_btn.pack(pady=5)

        self.reset_btn = tk.Button(
            self.window,
            text="New Game",
            font=("Arial", 12),
            command=self.reset_game,
            width=12,
        )
        self.reset_btn.pack(pady=5)

        self.feedback = tk.Label(
            self.window,
            text="",
            font=("Arial", 12),
            wraplength=350,
        )
        self.feedback.pack(pady=20)

    def check_guess(self):
        if self.game_over:
            return

        text = self.entry.get().strip()
        if not text.isdigit():
            self.feedback.config(text="Please enter a valid number.", fg="red")
            return

        guess = int(text)
        self.attempts += 1

        if guess < 1 or guess > 100:
            self.feedback.config(
                text="Number out of range! Guess between 1 and 100.", fg="red"
            )
            return

        if guess < self.secret:
            self.feedback.config(
                text=f"{guess} is too low! Try again.", fg="blue"
            )
        elif guess > self.secret:
            self.feedback.config(
                text=f"{guess} is too high! Try again.", fg="blue"
            )
        else:
            msg = f"Correct! {self.secret} was the number.\nYou got it in {self.attempts} attempt{'s' if self.attempts != 1 else ''}."
            self.feedback.config(text=msg, fg="green")
            self.game_over = True
            messagebox.showinfo("Congratulations!", msg)

        self.entry.delete(0, tk.END)

    def reset_game(self):
        self.secret = random.randint(1, 100)
        self.attempts = 0
        self.game_over = False
        self.feedback.config(text="")
        self.entry.delete(0, tk.END)
        self.entry.focus()

    def run(self):
        self.window.mainloop()


if __name__ == "__main__":
    GuessingGame().run()
