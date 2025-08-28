import sys


def readlines(filename):
    with open(filename) as file:
        return file.readlines()


def count_letters(lines, prompt):
    counts = {}
    for letter in prompt:
        counts[letter] = 0

    for line in lines:
        for letter in line.lower():
            if letter in counts:
                counts[letter] += 1

    return counts


def main(prompt, input_txt):
    raw_lines = readlines(input_txt)
    lines = []
    for raw_line in raw_lines:
        lines.append(raw_line.strip())
    result = count_letters(lines, prompt)
    print(result)


if __name__ == '__main__':
    main(sys.argv[1], sys.argv[2])
