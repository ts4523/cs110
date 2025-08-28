def doubles(text):
    """
    Replace all "oo" with "oooooo" and all "ee" with "eeeeee".
    Return the new text.
    """
    new_text = ''
    count_o = 0
    count_e = 0
    for letter in text:
        if letter == 'o':
            if count_o == 1:
                new_text += 'ooooo'
                count_o = 0
            else:
                new_text += letter
                count_o += 1
        elif letter == 'e':
            if count_e == 1:
                new_text += 'eeeee'
                count_e = 0
            else:
                new_text += letter
                count_e += 1
        else:
            count_e, count_o = 0, 0
            new_text += letter

    return new_text


def for_reals(text):
    """
    Replace all '%' with ' percent' and all '!' with ' (for reals).'
    Notice the spaces!    ^                           ^
    Return the new text.
    """
    new_text = ''
    for character in text:
        if character == '%':
            new_text += ' percent'
        elif character == '!':
            new_text += ' (for reals).'
        else:
            new_text += character

    return new_text


def is_vowel(letter):
    return letter in 'AEIOUaeiou'


def only_o(text):
    """
    Replace all vowels (aeiou) with 'o'
    Preserve the casing of each letter.
    Return the new text.

    Example:

    >>> only_o("I like to eat apples and bananas")
    "O loko to oot opplos ond bononos"
    """
    new_text = ''
    for letter in text:
        if is_vowel(letter):
            if letter.isupper():
                new_text += 'O'
            elif letter.islower():
                new_text += 'o'
        else:
            new_text += letter

    return new_text


def upper_vowels(text):
    """
    Make all vowels uppercase.
    Return the new text.
    """
    new_text = ''
    for letter in text:
        if is_vowel(letter):
            new_text += letter.upper()
        else:
            new_text += letter

    return new_text


if __name__ == '__main__':
    doubles('We seek good food with cheese.')
