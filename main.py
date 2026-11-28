import random

secret_number = random.randint(1, 100)

while True:
    user_guess = int(input("Guess a number between 1 and 100: "))

    if user_guess == secret_number:
        print(f"You guessed the number! It was {secret_number}")
        break
    elif user_guess < secret_number:
        print("The secret number is higher.")
    else:
        print("The secret number is lower.")

