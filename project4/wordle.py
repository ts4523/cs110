import sys
import random


def readlines(filename):
    with open(filename) as file:
        return file.readlines()


def get_guess(word, count):
    print(f"Guess # {count}: ")
    guess = input()
    new_string = ""
    for letter1, letter2 in zip(word, guess):
        if letter1 == letter2:
            new_string += "!"
        elif letter2 in word:
            new_string += "?"
        else:
            new_string += "*"

    print(new_string)
    if new_string == "!!!!!":
        return True

    return False


def main(input_txt, tries):
    count = 1
    bank = readlines(input_txt)
    word = random.choice(bank)
    word.strip()
    win = False

    while count <= int(tries) and win is False:
        win = get_guess(word, count)
        count += 1

    if win:
        print("Way to go!")
    else:
        print(f"Maybe next time. The answer is {word}.")


if __name__ == '__main__':
    main(sys.argv[1], sys.argv[2])
