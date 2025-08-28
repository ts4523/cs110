import sys


def readlines(filename):
    with open(filename) as file:
        return file.readlines()


def find_average(lines, job):
    total = 0
    count = 0
    for line in lines:
        split_line = line.split(',')
        number, gender, age, income, score, profession, work, family = split_line
        if number == "CustomerID":
            continue
        if profession == job:
            total += int(income)
            count += 1

    average = total//count
    return average


def main(input_file, job):
    lines = readlines(input_file)
    average = find_average(lines, job)
    print(f"The average income of {job} is {average}")


if __name__ == '__main__':
    main(sys.argv[1], sys.argv[2])
