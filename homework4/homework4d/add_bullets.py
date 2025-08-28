import sys


def readlines(filename):
    with open(filename) as file:
        return file.readlines()


def writelines(filename, content):
    with open(filename, 'w') as file:
        file.writelines(content)


def add_bullets(lines, bullet):
    new_lines = []
    for line in lines:
        new_lines.append(f"{bullet} {line}")
    return new_lines


def main(input_file, output_file, bullet):
    lines = readlines(input_file)
    lines = add_bullets(lines, bullet)
    writelines(output_file, lines)


if __name__ == '__main__':
    main(sys.argv[1], sys.argv[2], sys.argv[3])
# Write your code here.
# Remember to use a main block.
# You can see examples of this in your lab assignments and the guide.
