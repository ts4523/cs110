from byubit import Bit


def fix_right_hole(bit):
    bit.right()
    bit.move()
    bit.paint('blue')
    bit.left()
    bit.left()
    bit.move()
    bit.right()


def fix_left_hole(bit):
    bit.left()
    bit.move()
    bit.paint('blue')
    bit.right()
    bit.right()
    bit.move()
    bit.left()


def check_hole(bit):
    if bit.right_clear():
        fix_right_hole(bit)
    elif bit.left_clear():
        fix_left_hole(bit)


@Bit.worlds('fix-pipe')
def go(bit):
    while bit.front_clear():
        check_hole(bit)
        bit.move()

    check_hole(bit)


if __name__ == '__main__':
    go(Bit.new_bit)
