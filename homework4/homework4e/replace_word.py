import sys


def readlines(filename):
    with open(filename) as file:
        return file.readlines()


def writelines(filename, content):
    with open(filename, 'w') as file:
        file.writelines(content)


def replace_word(old_lines, old_word, new_word):
    new_lines = []
    for old_line in old_lines:
        new_line = old_line.replace(old_word, new_word)
        new_lines.append(new_line)

    return new_lines


def main(input_txt, output_txt, old_word, new_word):
    old_lines = readlines(input_txt)
    new_lines = replace_word(old_lines, old_word, new_word)
    writelines(output_txt, new_lines)


if __name__ == '__main__':
    main(sys.argv[1], sys.argv[2], sys.argv[3], sys.argv[4])
