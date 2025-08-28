import sys
import random


def readlines(filename):
    with open(filename) as file:
        return file.readlines()


def compare_letters(guess, word):
    for letter in guess:
        if letter in word:
            return True

    return False


def get_guesses(word):
    while True:
        guess = input("Guess a word: ")
        if guess == word:
            print("That's it!")
            break
        elif guess in word:
            print("almost")
        elif compare_letters(guess, word):
            print("close")
        else:
            print("nope")


def main(input_txt):
    lines = readlines(input_txt)
    line = random.choice(lines)
    word = line.strip()
    get_guesses(word)


if __name__ == '__main__':
    main(sys.argv[1])
