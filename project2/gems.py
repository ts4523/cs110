from byubit import Bit

# from project1.grassy_field import go_back


def check_color(bit):
    color = bit.get_color()
    bit.erase()
    return color


def go_back(bit, count):
    bit.right()
    bit.right()
    while count > 0:
        bit.move()
        count = count - 1

    bit.right()


def fill_pool(bit, color):
    bit.right()
    count = 0
    while bit.front_clear():
        bit.move()
        bit.paint(color)
        count = count + 1

    go_back(bit, count)


@Bit.worlds('gems', 'gems2')
def run(bit):
    color = check_color(bit)
    while bit.front_clear():
        if not bit.is_empty():
            color = check_color(bit)
        elif bit.right_clear():
            fill_pool(bit, color)

        bit.move()


if __name__ == '__main__':
    run(Bit.new_bit)
