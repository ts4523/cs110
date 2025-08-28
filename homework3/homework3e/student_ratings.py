# Enter ratings for this class.
# Each rating includes a score and a comment.
# Use a blank score to end.
# Score: 9.5
# Comment: Great class!
# Score: 8.3
# Comment: Good, but too much homework.
# Score: 9.2
# Comment: I like the teacher but don't like the material much.
# Score: 7.1
# Comment: I couldn't stay awake.
# Score: 8.8
# Comment: I learned a lot because the TAs were awesome.
# Score:
# Average rating: 8.6
# Comments:
# - Great class!
# - Good, but too much homework.
# - I like the teacher but don't like the material much.
# - I couldn't stay awake.
# - I learned a lot because the TAs were awesome.


def get_rating(ratings):
    while True:
        score = input('Score: ')
        if score == '':
            break

        comment = input('Comment: ')
        rating = (score, comment)
        ratings.append(rating)

    return ratings


def avg_score(ratings):
    score, count = 0, 0
    for rating in ratings:
        score += float(rating[0])
        count += 1

    average = round((score/count), 1)
    print(f'Average rating: {average}')


def print_ratings(ratings):
    print('Comments:')
    for rating in ratings:
        print(f'- {rating[1]}')


def main():
    print('Enter ratings for this class.')
    print('Each rating includes a score and a comment.')
    print('Use a blank score to end.')
    ratings = []
    get_rating(ratings)
    avg_score(ratings)
    print_ratings(ratings)


if __name__ == '__main__':
    main()
