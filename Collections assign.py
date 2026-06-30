def get_letter_grade(average):
    if average >= 90:
        return "A"
    elif average >= 80:
        return "B"
    elif average >= 70:
        return "C"
    elif average >= 60:
        return "D"
    else:
        return "F"


name = input("Enter the student name: ")

grade1 = int(input("Enter a grade: "))
grade2 = int(input("Enter a grade: "))
grade3 = int(input("Enter a grade: "))
grade4 = int(input("Enter a grade: "))
grade5 = int(input("Enter a grade: "))

grades = [grade1, grade2, grade3, grade4, grade5]
average = sum(grades) / len(grades)
letter = get_letter_grade(average)

print()
print(name)
print(f"Average: {average:g}")
print(f"Letter Grade: {letter}")