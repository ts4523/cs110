# Characters to block: blocked
# Replacement: *
# Word: fish
# fish
# Word: book
# ****
# Word: CHOOSE
# *H**S*
# Word:
def is_blocked(letter, block, replace):
    # new_letter = ''
    for character in block:
        if letter == character:
            return replace

    return letter


def block_words(block, replace):
    while True:
        word = input("Word: ")
        if word == '':
            break
        new_word = ''
        for letter in word:
            new_word += is_blocked(letter, block, replace)

        print(new_word)


def main():
    block = input("Characters to block: ")
    new_block = ''
    for letter in block:
        new_block += letter.upper()
        new_block += letter.lower()
    replace = input("Replacement: ")
    block_words(new_block, replace)


if __name__ == '__main__':
    main()
# Write your code here.
# Remember to use a main block.
# You can see examples of this in your lab assignments and the guide.
