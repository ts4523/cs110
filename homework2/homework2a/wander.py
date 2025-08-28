from byubit import Bit


def make_decision(bit):
    if bit.is_empty():
        bit.paint('red')
    elif bit.is_green():
        bit.left()
    elif bit.is_blue():
        bit.right()


@Bit.worlds('wander', 'wander2')
def go(bit):
    make_decision(bit)

    while bit.front_clear():
        bit.move()
        make_decision(bit)


if __name__ == '__main__':
    go(Bit.new_bit)
