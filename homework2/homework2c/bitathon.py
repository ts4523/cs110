from byubit import Bit


def green_run(bit):
    while not bit.is_blue():
        bit.paint('green')
        if bit.right_clear():
            bit.right()
            bit.move()
        elif bit.front_clear():
            bit.move()
        elif bit.left_clear():
            bit.left()
            bit.move()


def blue_swim(bit):
    bit.left()
    while bit.front_clear():
        bit.move()

    bit.left()
    bit.move()
    bit.right()
    bit.move()


def red_cycle(bit):
    while bit.front_clear():
        bit.paint('red')
        bit.move()

    bit.paint('red')


@Bit.worlds('bitathon', 'bitathon2')
def run(bit):
    green_run(bit)
    blue_swim(bit)
    red_cycle(bit)


if __name__ == '__main__':
    run(Bit.new_bit)
