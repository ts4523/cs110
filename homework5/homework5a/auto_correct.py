import sys


def readlines(filename):
    with open(filename) as file:
        return file.readlines()


def writelines(filename, content):
    with open(filename, 'w') as file:
        file.writelines(content)


corrections = {
        'teh': 'the',
        'adn': 'and',
        'thye': 'they',
        'yuo': 'you',
        'i': 'I'
    }


def make_correction(word):
    for incorrect, correct in corrections.items():
        if word == incorrect:
            return correct

    return word


def correction(lines):
    neat_lines = ''
    for line in lines:
        line = line.strip()
        split_line = line.split()
        new_line = []
        for word in split_line:
            new_line.append(make_correction(word))
        new_lines = ' '.join(new_line) + '\n'
        neat_lines += new_lines

    return neat_lines


def main(input_txt, output_txt):
    lines = readlines(input_txt)
    neat = correction(lines)
    # print(neat)
    writelines(output_txt, neat)


if __name__ == '__main__':
    main(sys.argv[1], sys.argv[2])
