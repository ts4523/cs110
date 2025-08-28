from byubit import Bit


def back_s(bit):
    bit.right()
    bit.right()
    back_part(bit)
    bit.left()
    back_part(bit)


def back_part(bit):
    while bit.front_clear():
        bit.move()


def paint_part_s(bit):
    while bit.front_clear():
        bit.paint('blue')
        bit.move()


def paint_s(bit):
    paint_part_s(bit)
    bit.right()
    paint_part_s(bit)
    bit.paint('blue')
    back_s(bit)


def check_s(bit):
    if bit.is_green():
        bit.left()
        paint_s(bit)
        bit.left()
        bit.move()
        bit.right()
        paint_s(bit)
        bit.right()


@Bit.worlds('blue-s', 'big-blue-s')
def run(bit):
    while bit.front_clear():
        check_s(bit)
        bit.move()
    
    check_s(bit)


if __name__ == '__main__':
    run(Bit.new_bit)
