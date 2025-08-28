import sys


def readlines(filename):
    with open(filename) as file:
        return file.readlines()

# 'foo'.lower()
# 'foo'.upper()
# 'foo' in 'why do we call it "foo"?'
# 'foo bar'.split()
# 'foo' in ['foo', 'bar']


def search_lines(lines, search_word):
    word_lines = []
    substring_lines = []
    for line in lines:
        split_line = line.split()
        if search_word in split_line:
            word_lines.append(line)
        if search_word in line:
            substring_lines.append(line)

    print(f'{len(word_lines)} lines had the word "{search_word}":')
    for line in word_lines:
        print(f"- {line}")
    print(f'{len(substring_lines)} lines had the substring "{search_word}":')
    for line in substring_lines:
        print(f"- {line}")


def main(input_txt, search_word):
    lines = readlines(input_txt)
    new_lines = []
    for line in lines:
        new_lines.append(line.strip())

    search_lines(new_lines, search_word)


if __name__ == '__main__':
    main(sys.argv[1], sys.argv[2])

# Write your code here.
# Remember to use a main block.
# You can see examples of this in your lab assignments and the guide.
