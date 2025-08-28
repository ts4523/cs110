from byubit import Bit


def go_to_green(bit):
    if bit.front_clear():
        bit.move()
    elif bit.right_clear():
        bit.right()


def paint_walls(bit):
    if bit.front_clear():
        bit.paint('blue')
        bit.move()
    else:
        bit.left()


@Bit.worlds('paint-and-exit', 'paint-and-exit2')
def run(bit):
    while not bit.is_blue():
        paint_walls(bit)

    bit.right()
    while not bit.is_green():
        go_to_green(bit)


if __name__ == '__main__':
    run(Bit.new_bit)
