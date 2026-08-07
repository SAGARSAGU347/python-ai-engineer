from analyzer import calculate_average
from analyzer import highest_marks
from analyzer import failed_students
from analyzer import grades

average= calculate_average()

print("Average marks of all students:", average)

highest_student = highest_marks()
print("Student with the highest marks:", highest_student[0])

"alternative way using f string to print the failed students"
failed = failed_students()

print("\n===== Failed Students =====")

for name, marks in failed.items():
    print(f"{name} : {marks}")              


for name, grade in grades().items():
    print(f"{name} : {grade}")