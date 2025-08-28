from byubit import Bit


def check_barcode(bit):
    if bit.is_blue():
        paint_barcode(bit)


def back_to_bottom(bit):
    bit.right()
    bit.right()
    while bit.front_clear():
        bit.move()

    bit.left()


def paint_barcode(bit):
    bit.left()
    while bit.front_clear():
        bit.move()
        bit.paint('blue')

    back_to_bottom(bit)


@Bit.worlds('barcode', 'barcode2')
def run(bit):
    while bit.front_clear():
        check_barcode(bit)
        bit.move()

    check_barcode(bit)


if __name__ == '__main__':
    run(Bit.new_bit)
