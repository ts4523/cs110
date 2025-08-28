# Write your code here.
# Remember to use a main block.
# You can see examples of this in your lab assignments and the guide.
from byubit import Bit


@Bit.empty_world(8, 8)
def paint_flower(bit):
    # move to start position
    bit.move()
    bit.move()
    bit.move()

    # paint the stem
    bit.paint('green')
    bit.move()
    bit.left()
    bit.move()
    bit.paint('green')
    bit.move()
    bit.paint('green')
    bit.move()
    bit.paint('green')

    # move to first 'column a' start position
    bit.left()
    bit.move()
    bit.move()
    bit.right()

    # paint first 'column a'
    bit.paint('red')
    bit.move()
    bit.paint('red')
    bit.move()
    bit.move()
    bit.paint('red')
    bit.move()
    bit.paint('red')

    # move to first 'column b' start position
    bit.right()
    bit.move()
    bit.right()

    # paint first 'column b'
    bit.paint('red')
    bit.move()
    bit.paint('red')
    bit.move()
    bit.paint('orange')
    bit.move()
    bit.paint('red')
    bit.move()
    bit.paint('red')

    # move to 'column c' start position
    bit.left()
    bit.move()
    bit.left()
    bit.move()

    # paint 'column c'
    bit.paint('orange')
    bit.move()
    bit.paint('orange')
    bit.move()
    bit.paint('orange')

    # move to second 'column b' start position
    bit.move()
    bit.right()
    bit.move()
    bit.right()

    # paint second 'column b'
    bit.paint('red')
    bit.move()
    bit.paint('red')
    bit.move()
    bit.paint('orange')
    bit.move()
    bit.paint('red')
    bit.move()
    bit.paint('red')

    # move to second 'column a' start position
    bit.left()
    bit.move()
    bit.left()

    # paint second 'column a'
    bit.paint('red')
    bit.move()
    bit.paint('red')
    bit.move()
    bit.move()
    bit.paint('red')
    bit.move()
    bit.paint('red')


if __name__ == '__main__':
    paint_flower(Bit.new_bit)
