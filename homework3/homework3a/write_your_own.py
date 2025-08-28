def get_name():
    name = input("What is your name? ")
    return name


def get_entree():
    entree = input("What entree do you want? ")
    return entree


def get_side():
    side = input("What side do you want? ")
    return side


def write_your_own():
    print("Welcome to Panda Express!")
    name = get_name()
    print("You are eligible for a free bowl!")
    entree = get_entree()
    side = get_side()
    print(f"{name} wants a bowl of {entree} with {side}!")


if __name__ == '__main__':
    write_your_own()
