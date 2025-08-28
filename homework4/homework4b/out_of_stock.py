# What items are out of stock?
# Item: toilet paper
# Item: eggs
# Item:
# What items would you like to purchase?
# Item: tuna
# Item: eggs
# I'm sorry, the item EGGS is out of stock.
# Item: spinach
# Item:
# You have 2 items:
# - tuna
# - spinach

def get_out_of_stock(out_of_stock):
    print("What items are out of stock?")
    while True:
        item = input("Item: ")
        if item == '':
            break
        out_of_stock.append(item)


def review_purchase(purchase):
    print(f"You have {len(purchase)} items:")
    for item in purchase:
        print(f"- {item}")


def get_purchase(out_of_stock, purchase):
    print("What items would you like to purchase?")
    while True:
        item = input("Item: ")
        buy = True
        if item == '':
            break
        for stock in out_of_stock:
            if item == stock:
                print(f"I'm sorry, the item {item.upper()} is out of stock.")
                buy = False
                break

        if buy is True:
            purchase.append(item)


def main():
    out_of_stock = []
    purchase = []
    get_out_of_stock(out_of_stock)
    get_purchase(out_of_stock, purchase)
    review_purchase(purchase)


if __name__ == '__main__':
    main()

# Write your code here.
# Remember to use a main block.
# You can see examples of this in your lab assignments and the guide.
