# Welcome to Papa John's!
# What is your name? <person enters name>
# What kind of pizza do you want? <person enters kind of pizza>
# What toppings do you want? <person enters toppings>
# <name> wants a <kind> pizza with <toppings>!


def get_name():
    name = input("What is your name? ")
    return name


def get_kind():
    kind = input("What kind of pizza do you want? ")
    return kind


def get_toppings():
    toppings = input("What toppings do you want? ")
    return toppings


def pizza_time():
    print("Welcome to Papa John's!")
    name = get_name()
    kind = get_kind()
    toppings = get_toppings()
    print(f"{name} wants a {kind} pizza with {toppings}!")


if __name__ == '__main__':
    pizza_time()
