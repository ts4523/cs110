import sys


def readlines(filename):
    with open(filename) as file:
        return file.readlines()


def count_letters(lines):
    counts = {}
    count = {}
    total = 0
    for line in lines:
        for letter in line:
            key = letter.lower()
            if key not in count:
                count[key] = 0
            count[key] += 1
            total += 1

    for key in count:
        counts[key] = round((count[key]/total), 3)

    return counts


def main(input_txt):
    lines = readlines(input_txt)
    counts = count_letters(lines)
    print(counts)


if __name__ == '__main__':
    main(sys.argv[1])
