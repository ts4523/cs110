from byubit import Bit


def get_treasure(bit):
    treasure = bit.get_color()
    bit.paint('blue')
    bit.move()
    return treasure


def travel_maze(bit):
    while not bit.is_green():
        if bit.front_clear():
            bit.paint('blue')
            bit.move()
        elif bit.right_clear():
            bit.right()
        elif bit.left_clear():
            bit.left()


def climb_cliff(bit, treasure):
    bit.left()
    while bit.is_green():
        bit.move()

    bit.right()
    bit.move()
    bit.paint(treasure)
    bit.move()


@Bit.worlds('escape', 'escape2')
def run(bit):
    treasure = get_treasure(bit)
    travel_maze(bit)
    climb_cliff(bit, treasure)


if __name__ == '__main__':
    run(Bit.new_bit)
