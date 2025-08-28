def get_phrases():
    phrases = []
    while True:
        phrase = input("Phrase: ")
        if not phrase:
            break
        phrases.append(phrase)
        
    return phrases


def make_lower_line(line):
    lower_line = []
    for word in line:
        strip_word = word.strip(",.!?")
        lower_word = strip_word.lower()
        lower_line.append(lower_word)

    return lower_line


def get_blue_score(phrases, key):
    scores = {}
    for phrase in phrases:
        line = phrase.split()
        lower_line = make_lower_line(line)

        if phrase not in scores:
            scores[phrase] = 0

        for word in key:
            if word in lower_line:
                scores[phrase] += 1

    return scores


def sort_scores(scores):
    ordered_scores = {}
    for phrase, score in scores.items():
        if score not in ordered_scores:
            ordered_scores[score] = []
        ordered_scores[score].append(phrase)
    return ordered_scores


def main():
    key = ['cougar', 'cougars', 'blue', 'byu']
    phrases = get_phrases()
    scores = get_blue_score(phrases, key)
    ordered_scores = sort_scores(scores)
    for score in ordered_scores:
        print(f"{score}:")
        for item in ordered_scores[score]:
            print(item)
        print()


if __name__ == '__main__':
    main()
