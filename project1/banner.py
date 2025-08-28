from byubit import Bit


def go_back(bit):
    bit.right()
    bit.right()

    while bit.front_clear():
        bit.move()

    bit.left()


def paint_red_column(bit):
    bit.left()

    while not bit.is_green():
        bit.paint('red')
        bit.move()

    bit.paint('red')
    go_back(bit)


@Bit.worlds("banner", "another_banner")
def banner(bit):
    paint_red_column(bit)

    while bit.front_clear():
        bit.move()
        paint_red_column(bit)


if __name__ == '__main__':
    banner(Bit.new_bit)
