import sys


def readlines(filename):
    with open(filename) as file:
        return file.readlines()


def writelines(filename, content):
    with open(filename, 'w') as file:
        file.writelines(content)


def remove_nan(lines):
    clean_lines = []
    for line in lines:
        if "NaN" not in line:
            clean_lines.append(line)

    return clean_lines


def main(input_txt, output_text):
    lines = readlines(input_txt)
    clean_lines = remove_nan(lines)
    writelines(output_text, clean_lines)


if __name__ == '__main__':
    main(sys.argv[1], sys.argv[2])
# Write your code here.
# Remember to use a main block.
# You can see examples of this in your lab assignments and the guide.
