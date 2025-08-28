import sys


def readlines(filename):
    with open(filename) as file:
        return file.readlines()


def value_count(lines, column):
    count = {}
    split_lines = []

    for line in lines:
        split_line = line.split(',')
        split_lines.append(split_line)

    for line in split_lines:
        value = line[int(column)]
        if value not in count:
            count[value] = 0
        count[value] += 1

    return count


def main(input_file, column):
    raw_lines = readlines(input_file)
    lines = []
    for line in raw_lines:
        lines.append(line.strip())
    result = value_count(lines, column)
    print(result)


if __name__ == '__main__':
    main(sys.argv[1], sys.argv[2])
