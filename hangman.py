import tkinter as tk
import random
import os

Max_Wrong = 6


def load_words(path: str) -> list:
    words = []
    try:
        with open(path, "r", encoding="utf-8") as f:
            for line in f:
                w = line.strip()
                if w:
                    words.append(w)
    except FileNotFoundError:
        words = ["python", "engineer", "developer", "cbh", "software"]
    return words


class HangmanApp(tk.Tk):
    def __init__(self) -> None:
        super().__init__()
        self.title("Hangman")
        self.resizable(False, False)

        script_dir = os.path.dirname(os.path.abspath(__file__))
        words_path = os.path.join(script_dir, "words.txt")
        self.words = load_words(words_path)

        self.secret_word = ""
        self.guessed_letters = set()
        self.wrong_guesses = 0
        self.game_over = False

        self._build_ui()
        self._new_game()

    def _build_ui(self) -> None:
        self.word_label = tk.Label(self, text="", font=("Clear Sans", 24))
        self.word_label.grid(row=0, column=0, columnspan=3, padx=10, pady=(10, 5))

        self.info_label = tk.Label(self, text="", font=("Clear Sans", 10))
        self.info_label.grid(row=1, column=0, columnspan=3, padx=10, pady=(0, 5))

        tk.Label(self, text="Enter a letter:").grid(row=2, column=0, padx=10, pady=5, sticky="e")
        self.guess_entry = tk.Entry(self, width=5, font=("Clear Sans", 14))
        self.guess_entry.grid(row=2, column=1, padx=5, pady=5)
        self.guess_button = tk.Button(self, text="Guess", command=self.on_guess)
        self.guess_button.grid(row=2, column=2, padx=10, pady=5)

        self.status_label = tk.Label(self, text="", font=("Clear Sans", 10), fg="blue")
        self.status_label.grid(row=3, column=0, columnspan=3, padx=10, pady=(5, 10))

        self.new_game_button = tk.Button(self, text="New Game", command=self._new_game)
        self.new_game_button.grid(row=4, column=0, columnspan=3, pady=(0, 10))

        self.bind("<Return>", lambda event: self.on_guess())

    def _new_game(self) -> None:
        import random
        self.secret_word = random.choice(self.words)
        self.guessed_letters = set()
        self.wrong_guesses = 0
        self.game_over = False
        self.status_label.config(text="New game started!", fg="blue")
        self._update_display()
        self.guess_entry.delete(0, tk.END)
        self.guess_entry.focus()

    def _update_display(self) -> None:
        display_chars = [(ch if ch in self.guessed_letters else "_") for ch in self.secret_word]
        self.word_label.config(text=" ".join(display_chars))

        guessed = " ".join(sorted(self.guessed_letters)) if self.guessed_letters else "(none)"
        info_text = f"Wrong guesses: {self.wrong_guesses}/{Max_Wrong}    |    Guessed: {guessed}"
        self.info_label.config(text=info_text)

        if self.game_over:
            self.guess_entry.config(state="disabled")
            self.guess_button.config(state="disabled")
        else:
            self.guess_entry.config(state="normal")
            self.guess_button.config(state="normal")

    def on_guess(self) -> None:
        if self.game_over:
            return

        guess = self.guess_entry.get().strip().lower()
        self.guess_entry.delete(0, tk.END)

        if len(guess) != 1 or not guess.isalpha():
            self.status_label.config(text="Please enter exactly one letter (a-z).", fg="red")
            return
        if guess in self.guessed_letters:
            self.status_label.config(text="You already guessed that letter.", fg="red")
            return

        self.guessed_letters.add(guess)

        if guess in self.secret_word:
            self.status_label.config(text="Good guess!", fg="green")
        else:
            self.wrong_guesses += 1
            self.status_label.config(text="Not in the word.", fg="red")

        if all(ch in self.guessed_letters for ch in self.secret_word):
            self.game_over = True
            self.status_label.config(text=f"You won! The word was '{self.secret_word}'.", fg="green")
        elif self.wrong_guesses >= Max_Wrong:
            self.game_over = True
            self.status_label.config(text=f"You lost! The word was '{self.secret_word}'.", fg="red")

        self._update_display()


def main() -> None:
    app = HangmanApp()
    app.mainloop()


if __name__ == "__main__":
    main()
