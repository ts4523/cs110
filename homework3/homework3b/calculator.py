# <empty line>
# What would you like to do?
#  1) Add
#  2) Subtract
#  3) Quit
# Option:


def calculator():
    run = True
    while run is True:
        print()
        print("What would you like to do?")
        print(" 1) Add")
        print(" 2) Subtract")
        print(" 3) Quit")
        option = input("Option: ")

        if option == '1':
            number1 = int(input("Number 1: "))
            number2 = int(input("Number 2: "))
            result = number1 + number2
            print(f"{result}")
        elif option == '2':
            number1 = int(input("Number 1: "))
            number2 = int(input("Number 2: "))
            result = number1 - number2
            print(f"{result}")
        elif option == '3':
            run = False
            return run
        else:
            print(f"Unrecognized response: {option}")


if __name__ == '__main__':
    calculator()
