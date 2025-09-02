# -------------------- FUNCTIONS --------------------
def calculate_avg(marks):
    total = sum(marks)
    average = total / len(marks)
    return total, average

def assign_grade(average):  
    if average >= 90:
        return 'A'
    elif average >= 80:
        return 'B'
    elif average >= 70:
        return 'C'
    elif average >= 60:
        return 'D'
    else:
        return 'F'

# -------------------- USER INPUT --------------------
num_students = int(input("Enter the number of students: "))

all_students = []  # List to store all student data

for i in range(num_students):
    student_name = input(f"\nEnter the name of student {i + 1}: ")
    roll_no = input(f"Enter roll number for {student_name}: ")
    
    num_subjects = int(input(f"Enter number of subjects for {student_name}: "))
    subjects = []
    marks = []

    for j in range(num_subjects):
        sub_name = input(f"Enter name of subject {j + 1}: ")
        subjects.append(sub_name)
        mark = float(input(f"Enter marks for {sub_name}: "))
        marks.append(mark)
    
    total, average = calculate_avg(marks)
    grade = assign_grade(average)

    print(f"\nTotal marks for {student_name}: {total}")
    print(f"Average marks for {student_name}: {average:.2f}")
    print(f"Grade for {student_name}: {grade}")

    # Store student data in dictionary
    student_data = {
        "name": student_name,
        "roll_no": roll_no,
        "total": total,
        "average": average,
        "grade": grade,
        "subjects": dict(zip(subjects, marks))  # Map subjects to marks
    }
    all_students.append(student_data)

# -------------------- DISPLAY ALL STUDENTS --------------------
print("\nAll students and their marks:")
for student in all_students:
    print(f"\nStudent: {student['name']} | Roll No: {student['roll_no']} | Total: {student['total']} | Average: {student['average']:.2f} | Grade: {student['grade']}")
    for sub, mark in student["subjects"].items():
        print(f"  {sub}: {mark}")
