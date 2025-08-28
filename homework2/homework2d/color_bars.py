from byubit import Bit


def check_and_paint(bit):
    if bit.is_blue():
        paint_blue(bit)
    elif bit.is_green():
        paint_green(bit)
    elif bit.is_red():
        paint_red(bit)


def paint_blue(bit):
    bit.left()
    while bit.front_clear():
        bit.move()
        bit.paint('blue')

    back_to_bottom(bit)


def paint_green(bit):
    bit.left()
    while bit.front_clear():
        bit.move()
        bit.paint('green')

    back_to_bottom(bit)


def paint_red(bit):
    bit.left()
    while bit.front_clear():
        bit.move()
        bit.paint('red')

    back_to_bottom(bit)


def back_to_bottom(bit):
    bit.right()
    bit.right()
    while bit.front_clear():
        bit.move()

    bit.left()


def check_color(bit):
    if bit.is_blue():
        color = 'blue'
        paint_color(bit, color)
    if bit.is_green():
        color = 'green'
        paint_color(bit, color)
    if bit.is_red():
        color = 'red'
        paint_color(bit, color)


def paint_color(bit, color):
    bit.left()
    while bit.front_clear():
        bit.move()
        bit.paint(color)

    back_to_bottom(bit)


@Bit.worlds('color-bars', 'color-bars2')
def run(bit):
    while bit.front_clear():
        check_color(bit)
        bit.move()

    check_color(bit)


if __name__ == '__main__':
    run(Bit.new_bit)
