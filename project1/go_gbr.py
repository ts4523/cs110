from byubit import Bit


def paint_green(bit):
    while not bit.is_green():
        bit.paint('green')
        bit.move()


def paint_blue(bit):
    while not bit.is_blue():
        bit.paint('blue')
        bit.move()


def paint_red(bit):
    while not bit.is_red():
        bit.paint('red')
        bit.move()


@Bit.worlds("go-go-go", "og-og-og")
def go_gbr(bit):
    paint_green(bit)
    bit.right()
    bit.move()
    paint_blue(bit)
    bit.left()
    bit.move()
    paint_red(bit)


if __name__ == '__main__':
    go_gbr(Bit.new_bit)
