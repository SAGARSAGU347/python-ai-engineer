from data import students

def calculate_average() -> float:
    """
    Calculate the average marks of all students.

    Returns:
        float: Average marks of all students.
    """
    if not students:
        return 0.0

    average_score = sum(students.values()) / len(students)
    return average_score
from data import students


def highest_marks() -> tuple:
    """
    Return the student with the highest marks.

    Returns:
        tuple: (Student Name, Marks)
    """
    return max(students.items(), key=lambda x: x[1])

def failed_students() -> dict:
    return {
    name: marks
    for name, marks in students.items()
    if marks < 40
}

def grades() -> dict:

    student_grades = {}

    for name, marks in students.items():
        if marks >= 90:
            student_grades[name] = "A"
        elif marks >= 80:
            student_grades[name] = "B"
        elif marks >= 70:
            student_grades[name] = "C"
        elif marks >= 60:
            student_grades[name] = "D"
        else:
            student_grades[name] = "F"

    return student_grades