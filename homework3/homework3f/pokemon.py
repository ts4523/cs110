# Name: Charmander
# Type: Fire
# HP: 39
# Name: Squirtle
# Type: Water
# HP: 44
# Name: Blastoise
# Type: Water
# HP: 79
# Name: Charizard
# Type: Fire
# HP: 78
# Name: Rattata
# Type: Normal
# HP: 30
# Name: Mudkip
# Type: Water
# HP: 50
# Name:
# Get max HP for type: Water
# Blastoise has the highest HP (79) for type Water.


def get_pokemon(pokemons):
    while True:
        name = input("Name: ")
        if name == '':
            break
        kind = input("Type: ")
        hp = int(input("HP: "))
        pokemon = (name, kind, hp)
        pokemons.append(pokemon)


def get_max_hp(pokemons):
    category = input("Get max HP for type: ")
    max_hp = 0
    for name, kind, hp in pokemons:
        if kind == category and hp > max_hp:
            max_hp = hp
            max_name = name
            max_kind = kind
            # max_pokemon = (name, kind, hp)
            # print(max_pokemon)

    print(f"{max_name} has the highest HP ({max_hp}) for type {max_kind}.")


def main():
    pokemons = []
    get_pokemon(pokemons)
    get_max_hp(pokemons)


if __name__ == '__main__':
    main()
