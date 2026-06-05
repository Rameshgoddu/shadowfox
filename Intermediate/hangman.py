import random

words = {
    "python": "Programming Language",
    "cricket": "Sport",
    "apple": "Fruit",
    "computer": "Electronic Device"
}

word = random.choice(list(words.keys()))

print("Hint:", words[word])

guessed = []

while True:

    display = ""

    for letter in word:
        if letter in guessed:
            display += letter + " "
        else:
            display += "_ "

    print("\nWord:", display)

    if "_" not in display:
        print("Congratulations! You Won!")
        break

    guess = input("Enter a letter: ").lower()

    guessed.append(guess)