# Word: fantastic
# Word: zip
# Word: sad
# Word: mark
# Word: wood
# Word: beautiful
# Word: amazing
# Word: greatness
# Word:
# Boundary: honors
# You have 8 words
# These are small:
# fantastic
# beautiful
# amazing
# greatness
# These are big:
# zip
# sad
# mark
# wood

def get_words():
    words = []
    while True:
        word = input("Word: ")
        if word == '':
            break

        words.append(word)
    return words


def split_words(words):
    bound = input("Boundary: ")
    print(f"You have {len(words)} words")
    print("These are small:")
    for word in words:
        if word < bound:
            print(word)
    print("These are big:")
    for word in words:
        if word > bound:
            print(word)


def main():
    words = get_words()
    split_words(words)


if __name__ == '__main__':
    main()
