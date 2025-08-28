from byubit import Bit


def clear_patch(bit):
    while not bit.is_green():
        if bit.is_blue():
            bit.erase()

        bit.move()


def reach_patch(bit):
    while not bit.is_green():
        bit.move()


def leave_patch(bit):
    while bit.front_clear():
        bit.move()


@Bit.worlds('remove-rocks', 'remove-rocks2')
def run(bit):
    reach_patch(bit)
    bit.move()
    clear_patch(bit)
    leave_patch(bit)


if __name__ == '__main__':
    run(Bit.new_bit)
