import tkinter as tk
import random
from tkinter.font import Font

# Create the window
window = tk.Tk()
window.title("Guess the Number!")
window.geometry("1000x600")

# Fonts
title_Font = Font(family="Helvetica", size=34, weight="bold")
win_font = Font(family="Helvetica", size=50, weight="bold", underline=True)
hint_font = Font(family="Helvetica", size=20, weight="bold")

# Title label
title_label = tk.Label(window, text="Guess The Number", font=title_Font)
title_label.pack()

#Hint
hint_label = tk.Label(window, text="Hint: it's between 1 and 100", font=hint_font)
hint_label.pack(pady=20)

confetti_pieces = []
for _ in range(300):  # Number of confetti pieces
    confetti = tk.Label(window, text="✦", fg=random.choice(["red", "blue", "green", "yellow", "purple", "orange"]))
    confetti_pieces.append(confetti)

def show_confetti():
    for confetti in confetti_pieces:
        confetti.place(x=random.randint(0, window.winfo_width()), y=random.randint(0, window.winfo_height()))

# Hide confetti initially
def hide_confetti():
    for confetti in confetti_pieces:
        confetti.place_forget()

hide_confetti()

# Get random number
number = random.randint(1, 100)
attempts = 0

# User input field
User = tk.Entry(window)
User.pack()

# Feedback label
feedback_label = tk.Label(window, text="")
feedback_label.pack()

# game
def increase_attempts(event=None):
    global attempts
    try:
        user_guess = float(User.get())
        difference = abs(user_guess - number)
        attempts += 1
        attempts_label.config(text=f"Attempts: {attempts}")

        if difference == 0:
            feedback_label.config(text="YOU WIN!", font=win_font)
            feedback_label.pack_forget()  # Forget current packing
            feedback_label.pack(side=tk.LEFT, anchor='w', fill=tk.Y)
            animate_win_label()
            hide_other_widgets()
            show_confetti()
        elif difference <=1:
            feedback_label.config(text="Lava!")
        elif difference <= 5:
            feedback_label.config(text="Very, very hot!")
        elif difference <= 10:
            feedback_label.config(text="Very hot!")
        elif difference <= 20:
            feedback_label.config(text="Hot!")
        elif difference <= 30:
            feedback_label.config(text="Warm!")
        elif difference <= 40:
            feedback_label.config(text="Cold.")
        elif difference <= 50:
            feedback_label.config(text="Very cold.")
        elif difference <=60:
            feedback_label.config(text="Very, very cold.")
        elif difference <= 70:
            feedback_label.config(text="Frozen.")
        else:
            feedback_label.config(text="Antarctica")
    except ValueError:
        feedback_label.config(text="Error! Not a Number!")

def hide_other_widgets():
    title_label.pack_forget()
    User.pack_forget()
    button.pack_forget()
    #attempts_label.pack_forget()
    hint_label.pack_forget()

# Animate the win label
def animate_win_label():
    colors = ["red", "blue", "green", "purple", "orange", "yellow"]
    feedback_label.config(fg=random.choice(colors))

    # Vibrate the label
    current_x, current_y = feedback_label.winfo_x(), feedback_label.winfo_y()
    feedback_label.place(x=current_x + random.randint(-2, 2), y=current_y + random.randint(-2, 2))

    window.after(100, animate_win_label)  

# Submit button and enter key
window.bind('<Return>', increase_attempts)
button = tk.Button(window, text="Submit", command=increase_attempts)
button.pack()

# Attempts label
attempts_label = tk.Label(window, text=f"Attempts: {attempts}")
attempts_label.pack()

# Start window
window.mainloop()
