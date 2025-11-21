import mysql.connector

con = mysql.connector.connect(
    host="localhost",
    user="root",
    password="3004",
    database="student_db"
)

cursor = con.cursor()

def calc_grade(total):
    if total >= 270: return 'A'
    elif total >= 240: return 'B'
    elif total >= 200: return 'C'
    else: return 'D'

def add_student():
    roll = int(input("Enter roll number: "))
    name = input("Enter name: ")
    m1 = int(input("Marks in Subject 1: "))
    m2 = int(input("Marks in Subject 2: "))
    m3 = int(input("Marks in Subject 3: "))
    total = m1 + m2 + m3
    grade = calc_grade(total)

    query = "INSERT INTO students VALUES (%s, %s, %s, %s, %s, %s, %s)"
    values = (roll, name, m1, m2, m3, total, grade)

    cursor.execute(query, values)
    con.commit()
    print("Student added successfully!\n")

def view_students():
    cursor.execute("SELECT * FROM students")
    data = cursor.fetchall()

    print("\n--- Student Records ---")
    for row in data:
        print(row)
    print()

def search_student():
    roll = int(input("Enter roll number to search: "))
    cursor.execute("SELECT * FROM students WHERE roll=%s", (roll,))
    data = cursor.fetchone()
    print("Result:", data, "\n")

def update_student():
    roll = int(input("Enter roll number to update: "))
    m1 = int(input("New Marks in Subject 1: "))
    m2 = int(input("New Marks in Subject 2: "))
    m3 = int(input("New Marks in Subject 3: "))

    total = m1 + m2 + m3
    grade = calc_grade(total)

    query = """
        UPDATE students 
        SET m1=%s, m2=%s, m3=%s, total=%s, grade=%s 
        WHERE roll=%s
    """
    cursor.execute(query, (m1, m2, m3, total, grade, roll))
    con.commit()
    print("Record updated!\n")

def delete_student():
    roll = int(input("Enter roll number to delete: "))
    cursor.execute("DELETE FROM students WHERE roll=%s", (roll,))
    con.commit()
    print("Record deleted!\n")

while True:
    print("""----- Student Result Management -----
    1. Add Student
    2. View Students
    3. Search Student
    4. Update Student
    5. Delete Student
    6. Exit
    """)
    choice = int(input("Enter choice: "))

    if choice == 1:
        add_student()
    elif choice == 2:
        view_students()
    elif choice == 3:
        search_student()
    elif choice == 4:
        update_student()
    elif choice == 5:
        delete_student()
    elif choice == 6:
        break
    else:
        print("Invalid choice")