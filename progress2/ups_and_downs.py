from byubit import Bit


def go_back(bit):
    bit.right()
    bit.right()
    while bit.front_clear():
        bit.move()


def paint_blue(bit):
    bit.left()
    bit.paint('blue')
    while bit.front_clear():
        bit.move()
        bit.paint('blue')

    go_back(bit)
    bit.left()


def paint_green(bit):
    bit.right()
    bit.paint('green')
    while bit.front_clear():
        bit.move()
        bit.paint('green')

    go_back(bit)
    bit.right()


def check_sides(bit):
    if not bit.right_clear():
        paint_blue(bit)
    elif not bit.left_clear():
        paint_green(bit)


@Bit.worlds('up-and-down', 'down-and-up')
def run(bit: Bit):
    while bit.front_clear():
        check_sides(bit)
        bit.move()

    check_sides(bit)


if __name__ == '__main__':
    run(Bit.new_bit)
