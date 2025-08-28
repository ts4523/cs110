# Item: Soul
# Item: Incredibles
# Item: Brave
# Item: Wall-e
# Item: Finding Nemo
# Item: A Bug's Life
# Item:
#
# Custom Bullet Point: *
# Custom Bullet Point: o
# Custom Bullet Point: -
# Custom Bullet Point:
#
# * Soul
# * Incredibles
# * Brave
# * Wall-e
# * Finding Nemo
# * A Bug's Life
#
# o Soul
# o Incredibles
# o Brave
# o Wall-e
# o Finding Nemo
# o A Bug's Life
#
# - Soul
# - Incredibles
# - Brave
# - Wall-e
# - Finding Nemo
# - A Bug's Life


def get_items():
    items = []
    while True:
        item = input("Item: ")
        if item == '':
            break
        items.append(item)

    return items


def get_bullet():
    bullets = []
    while True:
        bullet = input("Custom Bullet Point: ")
        if bullet == '':
            break
        bullets.append(bullet)

    return bullets


def print_items(items, bullets):
    for bullet in bullets:
        for item in items:
            print(f"{bullet} {item}")
        print()


def main():
    items = get_items()
    print()
    bullets = get_bullet()
    print()
    print_items(items, bullets)


if __name__ == '__main__':
    main()
