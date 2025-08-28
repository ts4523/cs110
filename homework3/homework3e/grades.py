# Enter scores for each student.
# Enter a blank student name to end.
# Student: Sarah
# Score: 90
# Student: John
# Score: 88
# Student: Peter
# Score: 85
# Student: Lana
# Score: 80
# Student:
# Bonus: 0.1
# Cutoff: 90
# High Scores:
# - 99.0: Sarah
# - 96.8: John
# - 93.5: Peter


def get_grades(grades):
    while True:
        name = input("Student: ")
        if name == '':
            break
        score = int(input("Score: "))
        grade = (name, score)
        grades.append(grade)

    return grades


def print_high_scores(grades):
    bonus = float(input("Bonus: "))
    cutoff = int(input("Cutoff: "))
    new_grades = []
    for score in grades:
        new_score = round((score[1] * (1 + bonus)), 1)
        new_grade = (new_score, score[0])
        new_grades.append(new_grade)
    print("High Scores:")
    for grade in new_grades:
        if grade[0] > cutoff:
            print(f"- {grade[0]}: {grade[1]}")


def main():
    print('Enter scores for each student.')
    print('Enter a blank student name to end.')
    grades = []
    get_grades(grades)
    print_high_scores(grades)


if __name__ == '__main__':
    main()
