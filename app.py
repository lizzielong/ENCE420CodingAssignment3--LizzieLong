import mysql.connector
from mysql.connector import Error

DB = {
    "host": "localhost",
    "user": "root",                 
    "password": "Lizziesam333---",  # actual MySQL root password
    "database": "SchoolDB",
    "port": 3306
}

def create_connection():
    try:
        conn = mysql.connector.connect(**DB)
        if conn.is_connected():
            print("Connected to SchoolDB")
        return conn
    except Error as e:
        print("Error while connecting:", e)
        return None

# ---------- Helpers ----------
def input_int(prompt):
    while True:
        try:
            return int(input(prompt))
        except ValueError:
            print("Please enter a number.")

def list_students():
    conn = create_connection(); 
    if not conn: return []
    cur = conn.cursor()
    cur.execute("SELECT student_id, name FROM Students ORDER BY student_id;")
    rows = cur.fetchall()
    conn.close()
    return rows

def list_courses():
    conn = create_connection(); 
    if not conn: return []
    cur = conn.cursor()
    cur.execute("SELECT course_id, course_name FROM Courses ORDER BY course_id;")
    rows = cur.fetchall()
    conn.close()
    return rows

# ---------- Actions ----------
def add_student():
    print("\nAdd Student")
    name = input("Name: ").strip()
    age = input_int("Age: ")
    major = input("Major: ").strip()
    conn = create_connection(); 
    if not conn: return
    cur = conn.cursor()
    cur.execute("INSERT INTO Students (name, age, major) VALUES (%s, %s, %s)", (name, age, major))
    conn.commit()
    print(f"✅ Added student '{name}' (id={cur.lastrowid})")
    conn.close()

def add_course():
    print("\nAdd Course")
    cname = input("Course name: ").strip()
    credits = input_int("Credits: ")
    conn = create_connection(); 
    if not conn: return
    cur = conn.cursor()
    cur.execute("INSERT INTO Courses (course_name, credits) VALUES (%s, %s)", (cname, credits))
    conn.commit()
    print(f"✅ Added course '{cname}' (id={cur.lastrowid})")
    conn.close()

def enroll_student():
    print("\nEnroll Student in Course")
    students = list_students()
    if not students:
        print("⚠️ No students found. Add a student first.")
        return
    for sid, name in students:
        print(f"  {sid}: {name}")
    sid = input_int("Choose student_id: ")

    courses = list_courses()
    if not courses:
        print("⚠️ No courses found. Add a course first.")
        return
    for cid, cname in courses:
        print(f"  {cid}: {cname}")
    cid = input_int("Choose course_id: ")

    grade = input("Grade (A/B/C/D/F or leave blank): ").strip().upper() or None

    conn = create_connection(); 
    if not conn: return
    cur = conn.cursor()
    try:
        cur.execute(
            "INSERT INTO Enrollments (student_id, course_id, grade) VALUES (%s, %s, %s)",
            (sid, cid, grade)
        )
        conn.commit()
        print("Enrollment added.")
    except Error as e:
        print("Could not enroll:", e.msg)
    finally:
        conn.close()

def show_student_enrollments():
    print("\nShow Student’s Enrollments")
    students = list_students()
    if not students:
        print("No students found.")
        return
    for sid, name in students:
        print(f"  {sid}: {name}")
    sid = input_int("Choose student_id: ")

    conn = create_connection(); 
    if not conn: return
    cur = conn.cursor()
    cur.execute("""
        SELECT s.name, c.course_name, COALESCE(e.grade, '-')
        FROM Enrollments e
        JOIN Students s ON e.student_id = s.student_id
        JOIN Courses  c ON e.course_id  = c.course_id
        WHERE s.student_id = %s
        ORDER BY c.course_name;
    """, (sid,))
    rows = cur.fetchall()
    if not rows:
        cur.execute("SELECT name FROM Students WHERE student_id = %s", (sid,))
        r = cur.fetchone()
        who = r[0] if r else f"ID {sid}"
        print(f"ℹ️ {who} has no enrollments yet.")
    else:
        print("\nStudent | Course | Grade")
        print("-" * 40)
        for name, course, grade in rows:
            print(f"{name} | {course} | {grade}")
    conn.close()

# ---------- Menu ----------
def main():
    while True:
        print("\n--- Student-Course Management ---")
        print("1) Add Student")
        print("2) Add Course")
        print("3) Enroll Student in Course")
        print("4) Show Student’s Enrollments")
        print("5) Exit")
        choice = input("Choose: ").strip()
        if choice == "1": add_student()
        elif choice == "2": add_course()
        elif choice == "3": enroll_student()
        elif choice == "4": show_student_enrollments()
        elif choice == "5":
            print("Bye!"); break
        else:
            print("Please choose 1–5.")

if __name__ == "__main__":
    main()
