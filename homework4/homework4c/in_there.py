import sys


def main():
    secret = sys.argv[1]
    while True:
        guess = input("Guess: ")
        if guess == secret:
            print("You got it!")
            break
        elif secret in guess:
            print("It's in there...")
        else:
            print("Nope.")


if __name__ == '__main__':
    main()
# Write your code here.
# Remember to use a main block.
# You can see examples of this in your lab assignments and the guide.
