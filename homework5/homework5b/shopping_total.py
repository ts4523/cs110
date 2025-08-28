import sys


def readlines(filename):
    with open(filename) as file:
        return file.readlines()


def make_dictionary(lines):
    dictionary = {}
    for line in lines:
        line = line.strip()
        item, num = line.split(',')
        dictionary[item] = num
    
    return dictionary


def make_list(items, prices):
    total = 0
    quantity, price = 0, 0
    for item in items:
        quantity = float(items[item])
        price = float(prices[item])
        total += (quantity * price)

    print(f"The total is ${round(total, 2)}")


def main(items_txt, prices_txt):
    item_lines = readlines(items_txt)
    price_lines = readlines(prices_txt)
    items = make_dictionary(item_lines)
    prices = make_dictionary(price_lines)
    make_list(items, prices)


if __name__ == '__main__':
    main(sys.argv[1], sys.argv[2])

# python shopping_total.py items.csv prices.csv
# The total is $1.75
