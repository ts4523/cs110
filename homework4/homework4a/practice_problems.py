def count_whitespace(string: str) -> int:
    """
    Count the number of whitespace characters in the string.
    """
    whitespace = 0
    for character in string:
        if character.isspace():
            whitespace += 1

    return whitespace


def keep_big_words(words: list[str]) -> list[str]:
    """
    Return a list of words with more than 3 uppercase letters.
    """
    big_words = []
    for word in words:
        uppercase = 0
        for character in word:
            if character.isupper():
                uppercase += 1

        if uppercase > 3:
            big_words.append(word)

    return big_words


def count_punctuation(word):
    punctuation = 0
    for character in word:
        if character.islower() or character.isspace():
            pass
        else:
            punctuation += 1

    return punctuation


def most_punctuation(words: list[str]) -> str:
    """
    Return the word with the most punctuation.
    """
    max_punctuation = 0
    max_word = None
    for word in words:
        punctuation = count_punctuation(word)
        if punctuation > max_punctuation or max_punctuation == 0:
            max_punctuation = punctuation
            max_word = word

    return max_word


def remove_punctuation(string: str) -> str:
    """
    Remove all punctuation from the string.
    """
    new_string = ''
    for character in string:
        if character.isalnum() or character.isspace():
            new_string += character

    return new_string


def replace_digits_with_asterisks(string: str) -> str:
    """
    Replace all digits in the string with asterisks.
    """
    new_string = ''
    for character in string:
        if character.isdigit():
            character = '*'
            new_string += character
        else:
            new_string += character

    return new_string
