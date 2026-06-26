import random

words = ["python", "computer", "hangman", "program", "keyboard"]
word = random.choice(words)

guessed_letters = []
guesses_left = 5

while guesses_left > 0:
    display = ""

    for letter in word:
        if letter in guessed_letters:
            display += letter + " "
        else:
            display += "_ "

    print("\nWord:", display.strip())
    print("Guesses left:", guesses_left)

    if "_" not in display:
        print("You won!")
        break

    guess = input("Enter a letter: ").lower()

    if len(guess) != 1 or not guess.isalpha():
        print("Please enter a single letter.")
        continue

    if guess in guessed_letters:
        print("You already guessed that letter.")
        continue

    guessed_letters.append(guess)

    if guess not in word:
        guesses_left -= 1
        print("Wrong guess!")

else:
    print("\nYou lost!")
    print("The word was:", word)