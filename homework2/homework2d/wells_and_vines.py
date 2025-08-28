from byubit import Bit


def back_to_level(bit, count):
    bit.right()
    bit.right()
    while count > 0:
        bit.move()
        count = count - 1


def paint_color(bit, color):
    count = 0
    while bit.front_clear():
        bit.move()
        count = count + 1
        bit.paint(color)

    back_to_level(bit, count)


def check_and_paint(bit):
    if bit.is_green():
        color = 'green'
        bit.left()
        paint_color(bit, color)
        bit.left()
    elif bit.right_clear():
        color = 'blue'
        bit.right()
        paint_color(bit, color)
        bit.right()


@Bit.worlds('wells-and-vines')
def run(bit):
    while bit.front_clear():
        check_and_paint(bit)
        bit.move()

    check_and_paint(bit)


if __name__ == '__main__':
    run(Bit.new_bit)
