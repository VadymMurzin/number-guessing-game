import random


def show_menu():
    print("""===== NUMBER GUESSING GAME =====
=====  Select difficulty  ======
1. Easy
2. Medium
3. Hard """)

show_menu()
choice_difficulty = int(input("Choose difficulty: "))
if choice_difficulty == 1:
    max_attempts = 10
    max_number = 50
elif choice_difficulty == 2:
    max_attempts = 7
    max_number = 100
elif choice_difficulty == 3:
    max_attempts = 5
    max_number = 200
else:
    print("Error")
    raise SystemExit

attempts = 0
secret_number = random.randint(1, max_number)

while attempts < max_attempts:
    user_guess = int(input(f"Guess a number between 1 and {max_number}: "))
    attempts += 1
    remaining_attempts = max_attempts - attempts
    if user_guess == secret_number:
        print(f"You guessed the number! It was {secret_number}")
        print(f"Attempts used: {attempts}")
        break
    elif user_guess < secret_number:
        print("The secret number is higher.")
    else:
        print("The secret number is lower.")
    print(f"Remaining attempts: {remaining_attempts}")
    if remaining_attempts == 0:
        print(f"Game over! The secret number was {secret_number}")


