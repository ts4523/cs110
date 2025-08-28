import sys


def readlines(filename):
    with open(filename) as file:
        return file.readlines()


def writelines(filename, content):
    with open(filename, 'w') as file:
        file.writelines(content)


def make_cipher(cipher_csv):
    raw_cipher = readlines(cipher_csv)
    cipher = {}
    for raw_line in raw_cipher:
        line = raw_line.strip().split(",")
        cipher[line[1]] = line[0]

    return cipher


def main(cipher_csv, input_txt, output_txt):
    plaintext = readlines(input_txt)
    cipher = make_cipher(cipher_csv)
    ciphertext = []
    for line in plaintext:
        for character in line:
            if character.isupper():
                if character.lower() in cipher:
                    ciphertext.append(cipher[character.lower()].upper())
            elif character in cipher:
                ciphertext.append(cipher[character])
            else:
                ciphertext.append(character)

    writelines(output_txt, ciphertext)


if __name__ == '__main__':
    main(sys.argv[1], sys.argv[2], sys.argv[3])
