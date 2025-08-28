import sys
from string import punctuation
# % python word_groups.py words.txt
# (5, 'a'): ['apple', 'aspen']
# (3, 'a'): ['ash', 'and']
# (5, 'p'): ['pears', 'plums']
# (6, 'p'): ['pretty', 'please']
# (5, 'w'): ['where']
# (4, 'w'): ['what', 'whom']


def readwords(filename):
    with open(filename) as file:
        return file.read().split()


def group_words(words):
    groups = {}
    for word in words:
        key = (len(word), word[0])
        if key not in groups:
            groups[key] = []

        groups[key].append(word)

    return groups


def main(input_txt):
    raw_words = readwords(input_txt)
    words = []
    for word in raw_words:
        words.append(word.lower().strip(punctuation))

    groups = group_words(words)
    for key, group in groups.items():
        print(f"{key}: {group}")


if __name__ == '__main__':
    main(sys.argv[1])
