from byubit import Bit


def paint_field(bit):
    bit.left()
    bit.paint('green')
    while bit.front_clear():
        bit.move()
        bit.paint('green')

    go_to_bottom(bit)


def find_exit(bit):
    bit.left()
    while not bit.right_clear():
        bit.move()

    bit.right()
    bit.move()


def go_to_bottom(bit):
    bit.right()
    bit.right()
    while bit.front_clear():
        bit.move()

    bit.left()


def enter_field(bit):
    bit.move()
    bit.right()
    while bit.front_clear():
        bit.move()

    bit.left()


@Bit.worlds('soccer', 'soccer2')
def go(bit):
    while bit.front_clear() or bit.left_clear() or bit.right_clear():
        enter_field(bit)
        while bit.front_clear():
            paint_field(bit)
            bit.move()

        paint_field(bit)
        find_exit(bit)
    pass


if __name__ == '__main__':
    go(Bit.new_bit)
