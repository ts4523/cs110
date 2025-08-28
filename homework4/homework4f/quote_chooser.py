import sys
import random


def readlines(filename):
    with open(filename) as file:
        return file.readlines()


def make_quote(lines):
    new_split_line = []
    split_line = lines.split('|')
    for line in split_line:
        new_split_line.append(line + '\n')
    quote = ''.join(new_split_line)
    return quote


def choose_quote(lines):
    line = random.choice(lines)
    return line


def main(input_txt):
    lines = readlines(input_txt)
    line = choose_quote(lines)
    quote = make_quote(line)
    print(quote)


if __name__ == '__main__':
    main(sys.argv[1])

# python quote_chooser.py test_files\quotes.txt
