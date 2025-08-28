from byubit import Bit


def right_down(bit):
    bit.move()
    bit.right()
    bit.move()


def paint_left_arm(bit):
    bit.paint('blue')
    right_down(bit)
    bit.left()
    bit.paint('blue')
    right_down(bit)


def paint_stalk(bit):
    bit.paint('blue')
    bit.move()
    bit.paint('blue')
    bit.move()
    bit.paint('blue')
    bit.left()
    bit.left()
    bit.move()
    bit.move()


def up_right(bit):
    bit.move()
    bit.right()
    bit.move()


def paint_right_arm(bit):
    up_right(bit)
    bit.paint('blue')
    bit.left()
    up_right(bit)
    bit.paint('blue')
    bit.move()
    bit.move()


def paint_y(bit):
    paint_left_arm(bit)
    paint_stalk(bit)
    paint_right_arm(bit)


@Bit.worlds('y')
def paint_the_ys(bit):
    paint_y(bit)
    bit.move()
    paint_y(bit)


if __name__ == '__main__':
    paint_the_ys(Bit.new_bit)
