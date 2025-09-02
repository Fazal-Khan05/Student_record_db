import mysql.connector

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

# -------------------- DATABASE CONNECTION --------------------
conn = mysql.connector.connect(
    host="localhost",
    user="root",       # replace with your MySQL username
    password="Fazalkhan@1",   # replace with your MySQL password
    database="student_record"
)

cursor = conn.cursor()

# Create table if it doesn't exist
cursor.execute("""
CREATE TABLE IF NOT EXISTS students (
    id INT AUTO_INCREMENT PRIMARY KEY,
    name VARCHAR(255),
    roll_no VARCHAR(50),
    total_marks FLOAT,
    average FLOAT,
    grade VARCHAR(2)
)
""")

# -------------------- USER INPUT --------------------
num_students = int(input("Enter the number of students: "))
num_subjects = int(input("Enter the number of subjects: "))

for i in range(num_students):
    student_name = input(f"\nEnter the name of student {i + 1}: ")
    roll_no = input(f"Enter roll number for {student_name}: ")
    marks = []

    for j in range(num_subjects):
        mark = float(input(f"Enter marks for subject {j + 1} for {student_name}: "))
        marks.append(mark)
    
    total, average = calculate_avg(marks)
    grade = assign_grade(average)

    print(f"\nThe total marks for {student_name} are: {total}")
    print(f"The average marks for {student_name} are: {average:.2f}")
    print(f"Grade for {student_name}: {grade}")

    # -------------------- INSERT INTO DATABASE --------------------
    cursor.execute("""
        INSERT INTO students (name, roll_no, total_marks, average, grade)
        VALUES (%s, %s, %s, %s, %s)
    """, (student_name, roll_no, total, average, grade))
    conn.commit()  # Save changes to DB

# -------------------- OPTIONAL: DISPLAY ALL STUDENTS --------------------
user_choice = input("\nDo you want to see student records? (y/n): ").strip().lower()
if user_choice == 'y':
    print("\nAll students in the database:")
    cursor.execute("SELECT * FROM students")
    for row in cursor.fetchall():
        print(row)
     
else:
    print("\nExiting without displaying records.")
    cursor.close()
    conn.close()
    exit()


# -------------------- CLOSE CONNECTION --------------------
cursor.close()
conn.close()
