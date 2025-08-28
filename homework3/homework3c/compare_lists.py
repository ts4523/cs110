# Enter a Fruit: apple
# Enter a Fruit:
# Enter a Vegetable: carrot
# Enter a Vegetable: squash
# Enter a Vegetable:
# Vegetables:
#  - carrot
#  - squash
# Fruits:
#  - apple
# You need more fruit!

def get_fruits():
    fruits = []
    while True:
        fruit = input("Enter a Fruit: ")
        if fruit == '':
            break
        fruits.append(fruit)

    return fruits


def get_vegetables():
    vegetables = []
    while True:
        vegetable = input("Enter a Vegetable: ")
        if vegetable == '':
            break
        vegetables.append(vegetable)

    return vegetables


def compare(fruits, vegetables):
    if len(fruits) < len(vegetables):
        print("Vegetables:")
        for vegetable in vegetables:
            print(f" - {vegetable}")
        print("Fruits:")
        for fruit in fruits:
            print(f" - {fruit}")
        print("You need more fruit!")
    elif len(fruits) > len(vegetables):
        print("Fruits:")
        for fruit in fruits:
            print(f" - {fruit}")
        print("Vegetables:")
        for vegetable in vegetables:
            print(f" - {vegetable}")
        print("You need more vegetables!")
    else:
        print("Fruits:")
        for fruit in fruits:
            print(f" - {fruit}")
        print("Vegetables:")
        for vegetable in vegetables:
            print(f" - {vegetable}")
        print("What a healthy balanced diet!")


def main():
    fruits = get_fruits()
    vegetables = get_vegetables()
    compare(fruits, vegetables)


if __name__ == '__main__':
    main()
