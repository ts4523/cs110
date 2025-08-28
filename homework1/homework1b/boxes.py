from byubit import Bit


def paint_box(bit):
    bit.paint('blue')
    bit.move()
    bit.paint('blue')
    bit.right()
    bit.move()
    bit.right()
    bit.paint('blue')
    bit.move()
    bit.paint('blue')


def paint_palet(bit):
    bit.paint('red')
    bit.move()
    bit.paint('red')
    bit.left()
    bit.move()
    bit.left()


def reset(bit):
    bit.left()
    bit.move()
    bit.left()
    bit.move()
    bit.right()
    bit.right()


def box_and_palet(bit):
    paint_palet(bit)
    paint_box(bit)
    reset(bit)


@Bit.worlds("boxes")
def stack_boxes(bit):
    box_and_palet(bit)
    box_and_palet(bit)
    box_and_palet(bit)


if __name__ == '__main__':
    stack_boxes(Bit.new_bit)
