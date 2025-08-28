# Welcome to Mad Libs!
# Please enter the following words:
# Noun: <person enters a noun>
# Adjective: <person enters an adjective>
# Noun: <person enters a noun
# Player: <person enters a character>
# Animal (Plural): <person enters an animal>
# <noun1> sat on a <noun2>. <noun1> had a <adjective> fall.
# All <character>'s <animal> and all the <character>'s men
# couldn't put <noun1> together again.


def get_noun1():
    noun1 = input("Noun: ")
    return noun1


def get_adjective():
    adjective = input("Adjective: ")
    return adjective


def get_noun2():
    noun2 = input("Noun: ")
    return noun2


def get_character():
    character = input("Player: ")
    return character


def get_animal():
    animal = input("Animal (Plural): ")
    return animal


def mad_libs_short():
    print("Welcome to Mad Libs!")
    print("Please enter the following words:")
    noun1 = get_noun1()
    adjective = get_adjective()
    noun2 = get_noun2()
    character = get_character()
    animal = get_animal()
    print(f"{noun1} sat on a {noun2}.")
    print(f"{noun1} had a {adjective} fall.")
    print(f"All {character}'s {animal} and all the {character}'s men couldn't put {noun1} together again.")


if __name__ == '__main__':
    mad_libs_short()
