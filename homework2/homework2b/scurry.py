from byubit import Bit


def can_move(bit):
    if bit.is_green():
        bit.paint('blue')
        bit.move()
    elif bit.front_clear():
        bit.paint('green')
        bit.move()
    elif bit.right_clear():
        bit.right()
    elif bit.left_clear():
        bit.left()


@Bit.worlds('scurry', 'scurry2')
def go(bit):
    while bit.front_clear() or bit.right_clear() or bit.left_clear():
        can_move(bit)

    bit.paint('green')


if __name__ == '__main__':
    go(Bit.new_bit)
