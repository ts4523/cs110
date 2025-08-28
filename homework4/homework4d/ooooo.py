import sys


def readlines(filename):
    with open(filename) as file:
        return file.readlines()


def writelines(filename, content):
    with open(filename, 'w') as file:
        file.writelines(content)


def is_vowel(letter):
    return letter in 'AEIOUaeiou'


def replace_vowels(lines):
    new_lines = []
    for line in lines:
        new_line = ''
        for letter in line:
            if is_vowel(letter):
                new_line += 'o'
            else:
                new_line += letter
        new_lines.append(new_line)

    return new_lines


def main(input_txt, output_txt):
    lines = readlines(input_txt)
    o_lines = replace_vowels(lines)
    writelines(output_txt, o_lines)


if __name__ == '__main__':
    main(sys.argv[1], sys.argv[2])

# Write your code here.
# Remember to use a main block.
# You can see examples of this in your lab assignments and the guide.
