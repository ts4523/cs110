import sys
# python voting.py food
# food: lasagna
# food: pizza
# food: chicken parmesan
# food: lasagna
# food: pizza
# food: pizza
# food:
# {'lasagna': 2, 'pizza': 3, 'chicken parmesan': 1}


def get_votes(prompt):
    votes = {}
    while True:
        vote = input(f'{prompt}: ')
        if not vote:
            break
        if vote not in votes:
            votes[vote] = 0
        votes[vote] += 1

    return votes


def main(prompt):
    votes = get_votes(prompt)
    print(votes)


if __name__ == '__main__':
    main(sys.argv[1])
