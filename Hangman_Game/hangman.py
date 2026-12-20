import random

def play_hangman():
    words = ["python", "computer", "program", "matrix", "variable"]
    secret_word = random.choice(words)

    guessed_letters = []
    wrong_attempts = 0
    max_attempts = 6

    print("Welcome to Hangman Game!")
    print("Guess the hidden word.")

    while wrong_attempts < max_attempts:
        display_word = ""

        for letter in secret_word:
            if letter in guessed_letters:
                display_word += letter + " "
            else:
                display_word += "_ "

        print("\nWord:", display_word)
        print("Wrong attempts:", wrong_attempts, "/", max_attempts)

        if all(letter in guessed_letters for letter in secret_word):
            print("Congratulations! You won!")
            break

        guess = input("Guess a letter: ").lower().strip()

        if len(guess) != 1 or guess not in "abcdefghijklmnopqrstuvwxyz":
            print("Please enter one valid English letter.")
            continue

        if guess in guessed_letters:
            print("You already guessed this letter!")
            continue

        guessed_letters.append(guess)

        if guess in secret_word:
            print("Correct guess!")
        else:
            print("Wrong guess!")
            wrong_attempts += 1

    if wrong_attempts == max_attempts:
        print("\nGame Over!")
        print("The correct word was:", secret_word)


play_hangman()
