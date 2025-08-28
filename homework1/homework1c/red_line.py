from byubit import Bit


def go_to_line(bit):
    while not bit.is_red():
        bit.move()


def paint_line(bit):
    while not bit.is_red():
        bit.paint('red')
        bit.move()


def go_to_room(bit):
    while bit.right_clear():
        bit.move()


@Bit.worlds('red-line')
def draw_line(bit):
    go_to_line(bit)
    bit.right()
    bit.move()
    paint_line(bit)
    bit.right()
    go_to_room(bit)


if __name__ == "__main__":
    draw_line(Bit.new_bit)

