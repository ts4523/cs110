import sys


def main():
    big = int(sys.argv[1])
    words = []
    while True:
        if len(words) == 5:
            break
        word = input("Word: ")
        if len(word) >= big:
            words.append(word)
        else:
            print("Too short.")

    for word in words:
        print(f"- {word}")


if __name__ == '__main__':
    main()
# Write your code here.
# Remember to use a main block.
# You can see examples of this in your lab assignments and the guide.
