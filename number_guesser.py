import random

def play_guessing_game():
    """Plays a number guessing game with the user."""

    secret_number = random.randint(1, 100)
    num_guesses = 0

    print("Welcome to the Number Guessing Game!")

    while True:
        try:
            guess = int(input("Guess a number between 1 and 100: "))
            num_guesses += 1

            if guess < secret_number:
                print("Too low!")
            elif guess > secret_number:
                print("Too high!")
            else:
                print(f"Congratulations! You guessed the number in {num_guesses} tries.")
                break
        except ValueError:
            print("Invalid input. Please enter a whole number.")

if __name__ == "__main__":
    play_guessing_game()
