import sys
import string


def read(filename):
    with open(filename) as file:
        return file.read()


def find_words(words, count):
    counts = {}
    matches = {}
    for word in words:
        if word not in counts:
            counts[word] = 0
        counts[word] += 1

    for word in counts:
        if counts[word] == int(count):
            matches[word] = int(count)

    return matches


def main(input_txt, count):
    line = read(input_txt)
    words = []
    split_line = line.split()
    for word in split_line:
        words.append(word.strip(string.punctuation).lower())

    matches = find_words(words, count)
    for word in matches:
        print(f"{word}: {matches[word]}")


if __name__ == '__main__':
    main(sys.argv[1], sys.argv[2])
# Write your code here.
# Remember to use a main block.
# You can see examples of this in your lab assignments and the guide.
