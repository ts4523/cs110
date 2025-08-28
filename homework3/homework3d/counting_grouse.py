# Enter an observation count: 50
# Enter an observation count: 75
# Enter an observation count: 100
# Enter an observation count: 25
# Enter an observation count: 0
# Enter an observation count: 30
# Enter an observation count:
# There are 280 total grouse.
# The smallest count is: 0
# The largest count is: 100
# Enter factor: 2
# The estimated grouse populations are:
# - 100
# - 150
# - 200
# - 50
# - 0
# - 60


def get_count():
    counts = []
    while True:
        count = input("Enter an observation count: ")
        if count == '':
            break
        count = int(count)
        counts.append(count)

    return counts


def print_data(counts):
    total = 0
    for count in counts:
        total = total + count
    print(f"There are {total} total grouse.")

    smallest = None
    for count in counts:
        if smallest is None or count < smallest:
            smallest = count
    print(f"The smallest count is: {smallest}")

    largest = None
    for count in counts:
        if largest is None or count > largest:
            largest = count
    print(f"The largest count is: {largest}")


def get_factor():
    factor = int(input("Enter factor: "))
    return factor


def print_estimates(factor, counts):
    estimates = []
    for count in counts:
        count = count * factor
        estimates.append(count)

    print("The estimated grouse populations are:")
    for estimate in estimates:
        print(f"- {estimate}")


def main():
    counts = get_count()
    print_data(counts)
    factor = get_factor()
    print_estimates(factor, counts)


if __name__ == '__main__':
    main()
