import random

# Predefined words
words = ["python", "apple", "computer", "program", "hangman"]

# Choose a random word
secret_word = random.choice(words)

# Store guessed letters
guessed_letters = []

# Wrong guesses allowed
max_attempts = 6
wrong_attempts = 0

print("=== Welcome to Hangman Game ===")

while wrong_attempts < max_attempts:

    # Display the word
    display_word = ""

    for letter in secret_word:
        if letter in guessed_letters:
            display_word += letter + " "
        else:
            display_word += "_ "

    print("\nWord:", display_word)

    # Check if player won
    if "_" not in display_word:
        print("\nCongratulations! You guessed the word:", secret_word)
        break

    guess = input("Enter a letter: ").lower()

    # Validate input
    if len(guess) != 1 or not guess.isalpha():
        print("Please enter only one alphabet.")
        continue

    # Already guessed
    if guess in guessed_letters:
        print("You already guessed that letter.")
        continue

    guessed_letters.append(guess)

    if guess in secret_word:
        print("Correct Guess!")
    else:
        wrong_attempts += 1
        print("Wrong Guess!")
        print("Remaining Attempts:", max_attempts - wrong_attempts)

else:
    print("\nGame Over!")
    print("The word was:", secret_word)