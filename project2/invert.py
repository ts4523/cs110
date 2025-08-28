from byubit import Bit


def next_row(bit):
    bit.left()
    bit.left()
    while bit.front_clear():
        bit.move()

    bit.right()
    bit.move()
    bit.right()


def back_to_bottom(bit):
    bit.right()
    while bit.front_clear():
        bit.move()

    bit.left()


def invert_color(bit):
    if bit.is_blue():
        bit.erase()
    else:
        bit.paint('blue')


def invert_row(bit):
    while bit.front_clear():
        invert_color(bit)
        bit.move()

    invert_color(bit)


@Bit.worlds('invert', 'invert2')
def run(bit):
    while bit.left_clear():
        invert_row(bit)
        next_row(bit)

    invert_row(bit)
    back_to_bottom(bit)


if __name__ == '__main__':
    run(Bit.new_bit)
