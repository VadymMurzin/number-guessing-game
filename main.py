import random


def show_menu():
    """Display the difficulty selection menu."""
    print("""===== NUMBER GUESSING GAME =====
=====  Select difficulty  ======
1. Easy
2. Medium
3. Hard """)


def select_difficulty():
    """Select difficulty and return game settings."""
    while True:
        try:
            choice_difficulty = int(input("Choose difficulty: "))
            if choice_difficulty < 1 or choice_difficulty > 3:
                raise ValueError("The difficulty is out of range.")
        except ValueError as e:
            print(f"Error: {e}")
            continue
        break

    if choice_difficulty == 1:
        max_attempts = 10
        max_number = 50
    elif choice_difficulty == 2:
        max_attempts = 7
        max_number = 100
    elif choice_difficulty == 3:
        max_attempts = 5
        max_number = 200
    return max_attempts, max_number


def get_user_guess(max_number):
    """Get and validate the player's guess."""
    while True:
        try:
            user_guess = int(input(f"Guess a number between 1 and {max_number}: "))
            if user_guess < 1 or user_guess > max_number:
                raise ValueError("The guess number is out of range.")
        except ValueError as e:
            print(f"Error: {e}")
            continue
        return user_guess


def play_game(max_attempts, max_number):
    """Run the number guessing game."""
    # Initialize game state
    attempts = 0
    secret_number = random.randint(1, max_number)
    # Main game loop
    while attempts < max_attempts:
        # Get the player's guess
        user_guess = get_user_guess(max_number)
        attempts += 1
        remaining_attempts = max_attempts - attempts
        # Check if the guess is correct
        if user_guess == secret_number:
            print(f"You guessed the number! It was {secret_number}")
            print(f"Attempts used: {attempts}")
            break
        elif user_guess < secret_number:
            print("The secret number is higher.")
        else:
            print("The secret number is lower.")
        print(f"Remaining attempts: {remaining_attempts}")
        # Check if all attempts are used
        if remaining_attempts == 0:
            print(f"Game over! The secret number was {secret_number}")


def main():
    """Run the game application."""
    # Select difficulty
    show_menu()
    max_attempts, max_number = select_difficulty()

    # Main game loop
    play_game(max_attempts, max_number)


if __name__ == "__main__":
    main()