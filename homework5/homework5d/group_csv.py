import sys
# A: ['Emma']
# B: ['Harold', 'Sarah']
# C+: ['McKayla']
# A-: ['Jose']
# B+: ['Jenna']
# F: ['Joshua']


def readlines(filename):
    with open(filename) as file:
        return file.readlines()


def readwords(filename):
    with open(filename) as file:
        return file.read().split()


def sort_lines(lines, col_a, col_b):
    groups = {}
    for word in lines:
        key = word[int(col_a)]
        if key not in groups:
            groups[key] = []

        groups[key].append(word[int(col_b)])

    return groups


def main(input_csv, col_a, col_b):
    raw_lines = readlines(input_csv)
    lines = []
    for line in raw_lines:
        lines.append(line.strip().split(","))
    groups = sort_lines(lines, col_a, col_b)

    for key, group in groups.items():
        print(f"{key}: {group}")


if __name__ == '__main__':
    main(sys.argv[1], sys.argv[2], sys.argv[3])
