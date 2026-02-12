import tkinter as tk
import random
import time
from tkinter import messagebox

# Word list for levels
easy_words = ["cat", "dog", "apple", "ball", "car", "sun", "tree", "milk", "fish", "moon"]
medium_words = ["python", "window", "garden", "elephant", "rocket", "planet", "school", "laptop", "keyboard"]
hard_words = ["aeroplane", "university", "beautiful", "adventure", "technology", "creativity", "dictionary"]

class TypingGame:
    def __init__(self, root):
        self.root = root
        self.root.title("Typing Game Challenge")
        self.root.geometry("900x600")
        self.root.config(bg="#EAF4F4")

        self.level = "easy"
        self.words = []
        self.time_limit = 30
        self.correct_words = 0
        self.mistakes = 0
        self.total_typed = 0
        self.start_time = None
        self.current_word = ""
        self.remaining_chances = 3

        self.rules_screen()

    def rules_screen(self):
        for widget in self.root.winfo_children():
            widget.destroy()

        title = tk.Label(self.root, text="🔥 Typing Challenge Game 🔥", font=("Helvetica", 26, "bold"), bg="#EAF4F4", fg="#333")
        title.pack(pady=20)

        rules = (
            "📜 GAME RULES:\n"
            "1️⃣ Choose a difficulty level: Easy, Medium, or Hard.\n"
            "2️⃣ You’ll get random words to type within a time limit.\n"
            "3️⃣ Type each word and press SPACE.\n"
            "4️⃣ Each mistake costs one chance. You get 3 chances.\n"
            "5️⃣ Accuracy and WPM will be shown at the end.\n\n"
            "Good luck and type fast! 🚀"
        )
        tk.Label(self.root, text=rules, font=("Helvetica", 14), bg="#EAF4F4", fg="#444", justify="left").pack(pady=10)

        tk.Label(self.root, text="Select Difficulty Level:", font=("Helvetica", 16, "bold"), bg="#EAF4F4").pack(pady=15)

        button_frame = tk.Frame(self.root, bg="#EAF4F4")
        button_frame.pack()

        tk.Button(button_frame, text="Easy", bg="#4CAF50", fg="white", font=("Helvetica", 14), width=10,
                  command=lambda: self.start_game("easy")).grid(row=0, column=0, padx=10)
        tk.Button(button_frame, text="Medium", bg="#FF9800", fg="white", font=("Helvetica", 14), width=10,
                  command=lambda: self.start_game("medium")).grid(row=0, column=1, padx=10)
        tk.Button(button_frame, text="Hard", bg="#F44336", fg="white", font=("Helvetica", 14), width=10,
                  command=lambda: self.start_game("hard")).grid(row=0, column=2, padx=10)

    def start_game(self, level):
        for widget in self.root.winfo_children():
            widget.destroy()

        self.level = level
        self.correct_words = 0
        self.mistakes = 0
        self.total_typed = 0
        self.remaining_chances = 3
        self.start_time = time.time()

        # Word pool and time by level
        if level == "easy":
            self.words = easy_words
            self.time_limit = 30
        elif level == "medium":
            self.words = medium_words
            self.time_limit = 45
        else:
            self.words = hard_words
            self.time_limit = 60

        self.current_word = random.choice(self.words)

        # Header
        tk.Label(self.root, text=f"Level: {level.capitalize()}", font=("Helvetica", 18, "bold"), bg="#EAF4F4").pack(pady=10)
        self.timer_label = tk.Label(self.root, text=f"Time Left: {self.time_limit}s", font=("Helvetica", 16), bg="#EAF4F4", fg="#333")
        self.timer_label.pack()

        self.word_label = tk.Label(self.root, text=self.current_word, font=("Helvetica", 32, "bold"), bg="#EAF4F4", fg="#333")
        self.word_label.pack(pady=40)

        self.entry = tk.Entry(self.root, font=("Helvetica", 18), justify="center")
        self.entry.pack(pady=10)
        self.entry.focus()
        self.entry.bind("<space>", self.check_word)

        self.stats_label = tk.Label(self.root, text="Correct: 0 | Mistakes: 0 | Chances Left: 3", font=("Helvetica", 14), bg="#EAF4F4", fg="#555")
        self.stats_label.pack(pady=10)

        self.update_timer()

    def check_word(self, event):
        typed = self.entry.get().strip()
        self.total_typed += 1

        if typed == self.current_word:
            self.correct_words += 1
        else:
            self.mistakes += 1
            self.remaining_chances -= 1
            if self.remaining_chances == 0:
                self.game_over("You ran out of chances 😢")
                return

        self.stats_label.config(text=f"Correct: {self.correct_words} | Mistakes: {self.mistakes} | Chances Left: {self.remaining_chances}")

        self.entry.delete(0, tk.END)
        self.current_word = random.choice(self.words)
        self.word_label.config(text=self.current_word)

    def update_timer(self):
        elapsed = int(time.time() - self.start_time)
        remaining = self.time_limit - elapsed
        self.timer_label.config(text=f"Time Left: {remaining}s")

        if remaining <= 0:
            self.game_over("⏰ Time’s up!")
        else:
            self.root.after(1000, self.update_timer)

    def game_over(self, reason):
        accuracy = (self.correct_words / self.total_typed * 100) if self.total_typed > 0 else 0
        wpm = (self.correct_words / (self.time_limit / 60))

        for widget in self.root.winfo_children():
            widget.destroy()

        tk.Label(self.root, text="🏁 GAME OVER 🏁", font=("Helvetica", 26, "bold"), bg="#EAF4F4").pack(pady=20)
        tk.Label(self.root, text=reason, font=("Helvetica", 16), bg="#EAF4F4", fg="#F44336").pack(pady=10)

        summary = (
            f"You typed {self.correct_words} words correctly out of {self.total_typed}.\n"
            f"Accuracy: {accuracy:.2f}%\n"
            f"Speed: {wpm:.2f} WPM\n"
        )
        tk.Label(self.root, text=summary, font=("Helvetica", 16), bg="#EAF4F4", fg="#333").pack(pady=10)

        paragraph = (
            "Typing speed and accuracy improve with regular practice. "
            "Try to focus on accuracy first, and then gradually increase your speed. "
            "Consistency is the key to becoming a fast and accurate typist! 💪"
        )
        tk.Label(self.root, text=paragraph, wraplength=700, font=("Helvetica", 13), bg="#EAF4F4", fg="#555", justify="center").pack(pady=10)

        tk.Button(self.root, text="Play Again", command=self.rules_screen, font=("Helvetica", 14),
                  bg="#4CAF50", fg="white", padx=10, pady=5).pack(pady=10)

        tk.Button(self.root, text="Exit", command=self.root.quit, font=("Helvetica", 14),
                  bg="#f44336", fg="white", padx=10, pady=5).pack()

# Run the game
if __name__ == "__main__":
    root = tk.Tk()
    TypingGame(root)
    root.mainloop()
