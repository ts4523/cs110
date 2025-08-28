from byubit import Bit


def check_to_paint(bit):
    if bit.is_empty():
        bit.paint('blue')
    elif bit.is_blue():
        bit.erase()


@Bit.worlds('invert', 'invert2', 'invert-careful')
def go(bit):
    while bit.front_clear():
        bit.move()
        check_to_paint(bit)


if __name__ == '__main__':
    go(Bit.new_bit)
