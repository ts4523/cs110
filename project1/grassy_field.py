from byubit import Bit


def go_back(bit):
    bit.right()
    bit.right()

    while bit.front_clear():
        bit.move()

    bit.left()


def paint_green_column(bit):
    bit.left()
    bit.paint('green')

    while bit.front_clear():
        bit.move()
        bit.paint('green')

    go_back(bit)


@Bit.worlds("grassy_field", "big_grassy_field")
def run(bit):
    paint_green_column(bit)

    while bit.front_clear():
        bit.move()
        paint_green_column(bit)


if __name__ == '__main__':
    run(Bit.new_bit)
