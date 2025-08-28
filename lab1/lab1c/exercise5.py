from byubit import Bit


def walk(bit):
    while not bit.right_clear():
        bit.move()


def swim(bit):
    while not bit.is_red():
        bit.move()


@Bit.worlds('dive-for-treasure', 'dive-for-deep-treasure')
def dive(bit):
    walk(bit)
    bit.right()
    swim(bit)
    bit.paint('blue')


if __name__ == "__main__":
    dive(Bit.new_bit)
