# python compare_strings.py
# Word 1: when
# Word 2: what
# **..
# Word 1: tacos
# Word 2: catch
# .*...
# Word 1:

def main():
    while True:
        word1 = input("Word 1: ")
        if word1 == '':
            break
        word2 = input("Word 2: ")
        key_word = ''
        for letter1, letter2 in zip(word1, word2):
            if letter1 == letter2:
                key_word += '*'
            else:
                key_word += '.'
        print(key_word)


if __name__ == '__main__':
    main()
