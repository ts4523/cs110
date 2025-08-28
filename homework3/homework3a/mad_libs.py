# Welcome to Mad Libs!
# Please enter the following words:
# Noun: <person enters noun>
# Adjective: <person enters adjective>
# Adjective: <person enters adjective>
# Noun: <person enters noun>
# Number: <person enters number>
# Adjective: <person enters adjective>
# Past-Tense Verb: <person enters verb>
# Game: <person enters game>
# Verb: <person enters verb>
# Once upon a time a student at found themselves in a <noun1> class. The teacher was so <adjective> that the student started to daydream about a <noun2>. Then the student woke up and realized that they were still in class. The teacher was so <adjective2> that they gave the student a <number> on the assignment. The student was so <adjective3> that he <past_tense_verb> the class and went home to play <game>. The moral of the story is that you should never <verb2> in class.

def get_noun():
    noun = input("Noun: ")
    return noun


def get_adjective():
    adjective = input("Adjective: ")
    return adjective


def get_number():
    number = input("Number: ")
    return number


def get_past_verb():
    past_verb = input("Past-Tense Verb: ")
    return past_verb


def get_verb():
    verb = input("Verb: ")
    return verb


def get_game():
    game = input("Game: ")
    return game


def mad_libs():
    print("Welcome to Mad Libs!")
    print("Please enter the following words:")
    noun1 = get_noun()
    adjective1 = get_adjective()
    adjective2 = get_adjective()
    noun2 = get_noun()
    number = get_number()
    adjective3 = get_adjective()
    past_verb = get_past_verb()
    game = get_game()
    verb = get_verb()
    print(f"Once upon a time a student at found themselves in a {noun1} class.")
    print(f"The teacher was so {adjective1} that the student started to daydream about a {noun2}.")
    print(f"Then the student woke up and realized that they were still in class.")
    print(f"The teacher was so {adjective2} that they gave the student a {number} on the assignment.")
    print(f"The student was so {adjective3} that he {past_verb} the class and went home to play {game}.")
    print(f"The moral of the story is that you should never {verb} in class.")


if __name__ == '__main__':
    mad_libs()
