# Enter player name: Willie Mays
# Enter player age: 10
# Enter player name: Mike Trout
# Enter player age: 4
# Enter player name: Cat Osterman
# Enter player age: 13
# Enter player name: Jocelyn Alo
# Enter player age: 15
# Enter player name: Mike Trout
# Enter player age: 8
# Enter player name: Ted Williams
# Enter player age: 9
# Enter player name: Dot Richardson
# Enter player age: 6
# Enter player name:
# Team Bigs
# Total members: 2
# Average age: 14
# Youngest age: 13
# Oldest age: 15
# Members
#  - Cat Osterman 13
#  - Jocelyn Alo 15
# Team Littles
# Total members: 5
# Average age: 7
# Youngest age: 4
# Oldest age: 10
# Members
#  - Willie Mays 10
#  - Mike Trout 4
#  - Mike Trout 8
#  - Ted Williams 9
#  - Dot Richardson 6


def get_players(bigs_players, littles_players):
    while True:
        name = input("Enter player name: ")
        if name == '':
            break
        age = int(input("Enter player age: "))
        player = (name, age)
        if age > 10:
            bigs_players.append(player)
        else:
            littles_players.append(player)

    return bigs_players, littles_players


def get_average(players):
    average = 0
    count = 0
    for name, age in players:
        average += age
        count += 1
    average_age = round(average/count)
    return average_age


def get_youngest(players):
    youngest = None
    for name, age in players:
        if youngest is None or age < youngest:
            youngest = age

    return youngest


def get_oldest(players):
    oldest = None
    for name, age in players:
        if oldest is None or age > oldest:
            oldest = age

    return oldest


def call_team(team_players):
    print(f"Total members: {len(team_players)}")
    average = get_average(team_players)
    print(f"Average age: {average}")
    youngest = get_youngest(team_players)
    print(f"Youngest age: {youngest}")
    oldest = get_oldest(team_players)
    print(f"Oldest age: {oldest}")
    print("Members")
    for name, age in team_players:
        print(f" - {name} {age}")


# def team_littles(littles_players):
#     print(f"Team members: {len(littles_players)}")
#     average = get_average(littles_players)
#     print(f"Average age: {average}")
#     youngest = get_youngest(littles_players)
#     print(f"Youngest age: {youngest}")
#     oldest = get_oldest(littles_players)
#     print(f"Oldest age: {oldest}")
#     print("Members")


def main():
    bigs_players = []
    littles_players = []
    bigs_players, littles_players = get_players(bigs_players, littles_players)
    print("Team Bigs")
    call_team(bigs_players)
    print("Team Littles")
    call_team(littles_players)


if __name__ == '__main__':
    main()
