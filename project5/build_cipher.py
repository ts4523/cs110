import sys
import string
import random


def writelines(filename, content):
    with open(filename, 'w') as file:
        file.writelines(content)


def main(output_csv):
    alphabet = string.ascii_lowercase
    cipher_alphabet = random.sample(alphabet, len(alphabet))
    cipher = []
    for letter1, letter2 in zip(cipher_alphabet, alphabet):
        cipher.append(f"{letter1},{letter2}\n")

    writelines(output_csv, cipher)


if __name__ == '__main__':
    main(sys.argv[1])
