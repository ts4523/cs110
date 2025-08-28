# Enter a student.
# Name: Eliza Snow
# Hometown: Becket
# School: BYU
# Enter a student.
# Name: George Smith
# Hometown: Provo
# School: UVU
# Enter a student.
# Name:
# BYU Students:
# - ELIZA SNOW
# Other Students:
# - George Smith

def enter_students(students):
    while True:
        print("Enter a student.")
        name = input("Name: ")
        if name is '':
            break
        hometown = input("Hometown: ")
        school = input("School: ")
        student = (name, hometown, school)
        students.append(student)

    return students


def capitalize_name(name):
    new_name = ''
    for character in name:
        if character.islower():
            new_character = character.upper()
            new_name += new_character
        else:
            new_name += character

    return new_name


def main():
    students = []
    enter_students(students)
    byu_students = []
    other_students = []
    for name, hometown, school in students:
        if school == 'BYU':
            new_name = capitalize_name(name)
            byu_student = (new_name, hometown, school)
            byu_students.append(byu_student)
        else:
            other_student = (name, hometown, school)
            other_students.append(other_student)

    print("BYU Students:")
    for new_name, hometown, school in byu_students:
        print(f"- {new_name}")

    print("Other Students:")
    for name, hometown, school in other_students:
        print(f"- {name}")


if __name__ == '__main__':
    main()
# Write your code here.
# Remember to use a main block.
# You can see examples of this in your lab assignments and the guide.
