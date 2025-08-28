# Guess a word: slate
# Lower!
# Guess a word: crane
# Higher!
# Guess a word: pickles
# Higher!
# Guess a word: quiz
# Lower!
# Guess a word: poodle
# Higher!
# Guess a word: python
# You got it!

def play(secret_word):
    while True:
        guess = input("Guess a word: ")
        if guess < secret_word:
            print("Higher!")
        elif guess > secret_word:
            print("Lower!")
        else:
            print("You got it!")
            break


if __name__ == '__main__':
    play('python')
