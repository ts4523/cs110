import sys


def readlines(filename):
    with open(filename) as file:
        return file.readlines()


def writelines(filename, content):
    with open(filename, 'w') as file:
        file.writelines(content)


# Customer ID
# Gender (Male/Female)
# Age (integer)
# Annual Income in Dollars (integer)
# Spending Score (from 1 to 100)
# Profession
# Work Experience (integer)
# Family Size (integer)
def is_old(lines, older):
    old_customers = []
    for line in lines:
        split_line = line.split(',')
        number, gender, age, income, score, profession, work, family = split_line
        # print(split_line)
        # print(number, age, older)
        if number == 'CustomerID':
            first_line = ','.join(split_line)
            old_customers.append(first_line)
            continue
        if int(age) > int(older):
            old_customer = ','.join(split_line)
            old_customers.append(old_customer)

    return old_customers


def main(input_file, output_file, older):
    lines = readlines(input_file)
    old_customers = is_old(lines, older)
    writelines(output_file, old_customers)


if __name__ == '__main__':
    main(sys.argv[1], sys.argv[2], sys.argv[3])
