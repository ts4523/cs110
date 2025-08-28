import sys


def readlines(filename):
    with open(filename) as file:
        return file.readlines()


def split_numbers(lines):
    sum_num = 0
    for line in lines:
        numbers = line.split()
        for number in numbers:
            num = int(number)
            sum_num += num

    return sum_num


def main(input_txt):
    lines = readlines(input_txt)
    sum_num = split_numbers(lines)
    print(f"The total is {sum_num}")


if __name__ == '__main__':
    main(sys.argv[1])
