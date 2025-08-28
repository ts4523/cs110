# Date idea: Running
# Date cost: 0
# Date idea: IC Cream
# Date cost: 15
# Date idea: Bowling
# Date cost: 20
# Date idea: Fancy Dinner
# Date cost: 70
# Date idea: Hiking the Y
# Date cost: 0
# Date idea:
# Get max cost for date: 20
# Here are all the dates below $20:
# - Running costs $0.
# - IC Cream costs $15.
# - Bowling costs $20.
# - Hiking the Y costs $0.


def get_dates(dates):
    while True:
        idea = input("Date idea: ")
        if idea == '':
            break
        cost = int(input("Date cost: "))
        date = (idea, cost)
        dates.append(date)


def organize_dates(dates):
    max_cost = int(input("Get max cost for date: "))
    print(f"Here are all the dates below ${max_cost}:")
    for idea, cost in dates:
        if cost <= max_cost:
            print(f"- {idea} costs ${cost}.")


def main():
    dates = []
    get_dates(dates)
    organize_dates(dates)


if __name__ == '__main__':
    main()
