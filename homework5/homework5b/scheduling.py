import sys


def readlines(filename):
    with open(filename) as file:
        return file.readlines()


def assign_timeslots(names, timeslots):
    assignments = {}
    for name, timeslot in zip(names, timeslots):
        assignments[name] = timeslot

    return assignments


def ask_timeslots(names, assignments):
    while True:
        name = input("Name: ")
        if name == '':
            break
        if name in names:
            print(f'{name} is assigned {assignments[name]}')
        else:
            print(f"{name} is not assigned a timeslot")


def clean(raw_list):
    new_list = []
    for item in raw_list:
        new_item = item.strip()
        new_list.append(new_item)

    return new_list


def main(names_txt, times_txt):
    raw_names = readlines(names_txt)
    raw_timeslots = readlines(times_txt)
    names = clean(raw_names)
    timeslots = clean(raw_timeslots)
    assignments = assign_timeslots(names, timeslots)
    ask_timeslots(names, assignments)


if __name__ == '__main__':
    main(sys.argv[1], sys.argv[2])
