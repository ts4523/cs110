from byubit import Bit


def back_to_start(bit):
    bit.right()
    bit.right()
    while bit.front_clear():
        bit.move()

    bit.left()
    while bit.front_clear():
        bit.move()

    bit.left()


def check_line(bit):
    line = 1
    color = 'empty'
    while bit.front_clear():
        if not bit.is_empty():
            color = bit.get_color()
            line = line * -1
        if line < 0:
            bit.paint(color)

        bit.move()


def next_row(bit):
    bit.left()
    bit.left()
    while bit.front_clear():
        bit.move()

    bit.right()
    bit.move()
    bit.right()


@Bit.worlds('more-lines')
def run(bit):
    while bit.left_clear():
        check_line(bit)
        next_row(bit)

    check_line(bit)
    back_to_start(bit)


if __name__ == '__main__':
    run(Bit.new_bit)
