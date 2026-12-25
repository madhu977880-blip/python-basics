"""Calculate total, percentage, and grade for five subjects."""

SUBJECT_COUNT = 5
MAX_MARKS_PER_SUBJECT = 100
PASS_MARK = 35

try:
    marks = []

    for subject_number in range(1, SUBJECT_COUNT + 1):
        mark = float(input(f"Enter marks for subject {subject_number} (0-100): "))

        if mark < 0 or mark > MAX_MARKS_PER_SUBJECT:
            raise ValueError("Marks must be between 0 and 100.")

        marks.append(mark)

    total = sum(marks)
    maximum_total = SUBJECT_COUNT * MAX_MARKS_PER_SUBJECT
    percentage = (total / maximum_total) * 100

    if any(mark < PASS_MARK for mark in marks):
        grade = "Fail"
    elif percentage >= 90:
        grade = "A"
    elif percentage >= 80:
        grade = "B"
    elif percentage >= 70:
        grade = "C"
    elif percentage >= 60:
        grade = "D"
    else:
        grade = "Fail"

    print("\n----- Student Result -----")
    print(f"Total Marks: {total:g} / {maximum_total}")
    print(f"Percentage: {percentage:.2f}%")
    print(f"Grade: {grade}")

except ValueError as error:
    print("Error:", error)
