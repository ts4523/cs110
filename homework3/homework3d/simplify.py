# Enter a word: horse
# Enter a word: cat
# Enter a word: dog
# Enter a word: question
# Enter a word: hello
# Enter a word: fantastic
# Enter a word: great
# Enter a word: slow
# Enter a word: fast
# Enter a word: walking
# Enter a word:
# Enter a length: 5
# There are 7 short words:
# - horse
# - cat
# - dog
# - hello
# - great
# - slow
# - fast


def get_word():
    words = []
    while True:
        word = input("Enter a word: ")
        if word == '':
            break
        words.append(word)

    return words


def get_limit():
    limit = int(input("Enter a length: "))
    return limit


def compare(words, limit):
    shorts = []
    number = 0
    for word in words:
        if len(word) <= limit:
            shorts.append(word)
            number += 1

    print(f"There are {number} short words:")
    for short in shorts:
        print(f"- {short}")


def main():
    words = get_word()
    limit = get_limit()
    compare(words, limit)


if __name__ == '__main__':
    main()
