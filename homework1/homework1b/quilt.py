from byubit import Bit


def red_border(bit):
    bit.paint('red')
    bit.move()
    bit.paint('red')
    bit.move()
    bit.paint('red')


def three_greens(bit):
    bit.paint('green')
    bit.move()
    bit.paint('green')
    bit.move()
    bit.paint('green')


def green_blue_green(bit):
    bit.paint('green')
    bit.move()
    bit.paint('blue')
    bit.move()
    bit.paint('green')


def green_and_blue_square(bit):
    three_greens(bit)
    turn_left(bit)
    green_blue_green(bit)
    turn_right(bit)
    three_greens(bit)


def turn_right(bit):
    bit.right()
    bit.move()
    bit.right()


def turn_left(bit):
    bit.left()
    bit.move()
    bit.left()


def one_section(bit):
    red_border(bit)
    turn_right(bit)
    green_and_blue_square(bit)
    turn_left(bit)


@Bit.worlds("quilt")
def make_a_quilt(bit):
    bit.left()
    one_section(bit)
    one_section(bit)
    one_section(bit)
    red_border(bit)
    bit.right()
    bit.right()
    bit.move()
    bit.move()
    bit.left()


if __name__ == '__main__':
    make_a_quilt(Bit.new_bit)
