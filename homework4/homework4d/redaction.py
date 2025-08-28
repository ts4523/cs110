import sys


def readlines(filename):
    with open(filename) as file:
        return file.readlines()


def writelines(filename, content):
    with open(filename, 'w') as file:
        file.writelines(content)


def redact(lines, substring):
    redacted_lines = []
    for line in lines:
        redacted_line = line.replace(substring, '****')
        # for character in line:
        # if substring in line:
        #     redacted_line += '****'
        # else:
        #     redacted_line += character
        redacted_lines.append(redacted_line)

    return redacted_lines


def main(input_txt, output_txt, substring):
    lines = readlines(input_txt)
    redacted_lines = redact(lines, substring)
    writelines(output_txt, redacted_lines)


if __name__ == '__main__':
    main(sys.argv[1], sys.argv[2], sys.argv[3])
# Write your code here.
# Remember to use a main block.
# You can see examples of this in your lab assignments and the guide.
