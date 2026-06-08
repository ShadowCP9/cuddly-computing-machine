import random
import tkinter as tk
from tkinter import messagebox, simpledialog


def play_math_guessing_game(
    max_attempts: int = 7, low_boundary: int = 10, high_boundary: int = 99) -> None:
    # Runs a mathematical number boundary guessing game using Tkinter dialogs.
    current_low = low_boundary
    current_high = high_boundary
    hint_message = "Guess something first to get a hint"
    game_won = False

    for attempt in range(max_attempts):
        attempts_remaining = max_attempts - attempt
        dialog_prompt = f"Guess the number! ({attempts_remaining} tries remaining)\n\nCurrent Hint: {hint_message}"

        # Input validation loop
        while True:
            player_guess = simpledialog.askinteger("Guess", dialog_prompt)

            # Handle user pressing 'Cancel' safely
            if player_guess is None:
                messagebox.showinfo("Game Over", "You quit the game.")
                return

            # Check if the guess is within bounds
            if player_guess > current_high or player_guess < current_low:
                messagebox.showerror(
                    "Invalid Guess",
                    f"Please guess a number between {current_low} and {current_high}.",
                )
                continue

            break  # Valid input received

        # Tie-breaker logic: if guess is perfectly in the middle of our boundaries
        if (player_guess - current_low) == (current_high - player_guess):
            choose_lower_path = random.choice([True, False])
        else:
            choose_lower_path = (player_guess - current_low) > (
                current_high - player_guess
            )

        # Core Game Logic (Binary Search Boundary Shifts)
        if choose_lower_path:
            current_high = player_guess
            if current_high - current_low == 1:
                game_won = True
                break
            hint_message = "Lower"
        else:
            current_low = player_guess
            if current_high - current_low == 1:
                game_won = False
                break
            hint_message = "Higher"

    # Display final results
    if game_won:
        messagebox.showinfo(
            "Victory!", f"You won! The final number was successfully trapped."
        )
    else:
        messagebox.showinfo(
            "Game Over",
            "You lost, try again!\n\nHint: The computer never actually picked a secret number!",
        )


if __name__ == "__main__":
    # Initialize hidden Tkinter root window
    root = tk.Tk()
    root.withdraw()

    # Prompt user for custom difficulty setup
    custom_tries = simpledialog.askinteger(
        "Difficulty Setup",
        "Enter number of tries:\n(Default is 7. Try 9 if you are still learning the math puzzle!)",
    )

    # Use default 7 tries if user clicks cancel or enters nothing
    if custom_tries is None or custom_tries <= 0:
        custom_tries = 7

    play_math_guessing_game(max_attempts=custom_tries)
