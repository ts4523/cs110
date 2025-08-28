from byubit import Bit


def go_to_lake(bit):
    while not bit.is_blue():
        bit.paint('green')
        bit.move()


def go_to_stop(bit):
    while not bit.is_red():
        bit.paint('green')
        bit.move()


@Bit.worlds('go-to-lake', 'go-to-another-lake')
def go(bit):
    go_to_stop(bit)
    bit.left()
    bit.move()
    go_to_lake(bit)


if __name__ == "__main__":
    go(Bit.new_bit)
