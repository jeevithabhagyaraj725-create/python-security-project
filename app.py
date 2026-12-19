import sqlite3
import hashlib
import secrets
import hmac
import re

DB_NAME = "students.db"


# Database connection
def connect_db():
    return sqlite3.connect(DB_NAME)


# Create database tables
def create_database():
    conn = connect_db()
    cursor = conn.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS students (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT NOT NULL,
            mark INTEGER NOT NULL
        )
    """)

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS admins (
            username TEXT PRIMARY KEY,
            salt BLOB NOT NULL,
            password_hash BLOB NOT NULL
        )
    """)

    conn.commit()
    conn.close()


# Password hashing
def hash_password(password, salt=None):
    if salt is None:
        salt = secrets.token_bytes(16)

    hashed = hashlib.pbkdf2_hmac(
        "sha256",
        password.encode(),
        salt,
        200000
    )

    return salt, hashed


# Admin registration
def register_admin():
    username = input("Create username: ").strip()
    password = input("Create password: ")

    if not re.fullmatch(r"[A-Za-z0-9_]{3,30}", username):
        print("Invalid username!")
        return

    if len(password) < 10:
        print("Password must contain at least 10 characters!")
        return

    salt, hashed = hash_password(password)

    try:
        conn = connect_db()
        cursor = conn.cursor()

        cursor.execute(
            "INSERT INTO admins VALUES (?, ?, ?)",
            (username, salt, hashed)
        )

        conn.commit()
        print("Admin registered successfully!")

    except sqlite3.IntegrityError:
        print("Username already exists!")

    finally:
        conn.close()


# Admin login
def login():
    username = input("Username: ").strip()
    password = input("Password: ")

    conn = connect_db()
    cursor = conn.cursor()

    cursor.execute(
        "SELECT salt, password_hash FROM admins WHERE username = ?",
        (username,)
    )

    result = cursor.fetchone()
    conn.close()

    if result is None:
        print("Invalid login!")
        return False

    salt, stored_hash = result
    _, entered_hash = hash_password(password, salt)

    if hmac.compare_digest(stored_hash, entered_hash):
        print("Login successful!")
        return True

    print("Invalid login!")
    return False


# Input validation
def validate_student(name, mark):
    name = name.strip()

    if not re.fullmatch(r"[A-Za-z][A-Za-z .'-]{1,49}", name):
        raise ValueError("Invalid student name!")

    mark = int(mark)

    if mark < 0 or mark > 100:
        raise ValueError("Mark must be between 0 and 100!")

    return name, mark


# Add student
def add_student():
    try:
        name = input("Enter student name: ")
        mark = input("Enter student mark: ")

        name, mark = validate_student(name, mark)

        conn = connect_db()
        cursor = conn.cursor()

        # Parameterized query prevents SQL injection
        cursor.execute(
            "INSERT INTO students (name, mark) VALUES (?, ?)",
            (name, mark)
        )

        conn.commit()
        conn.close()

        print("Student added successfully!")

    except ValueError as error:
        print("Input error:", error)


# View students
def view_students():
    conn = connect_db()
    cursor = conn.cursor()

    cursor.execute("SELECT * FROM students")

    records = cursor.fetchall()

    if not records:
        print("No student records found!")

    for student in records:
        print(student)

    conn.close()


# Delete student
def delete_student():
    try:
        student_id = int(input("Enter student ID: "))

        if student_id <= 0:
            print("Invalid ID!")
            return

        conn = connect_db()
        cursor = conn.cursor()

        cursor.execute(
            "DELETE FROM students WHERE id = ?",
            (student_id,)
        )

        conn.commit()

        if cursor.rowcount:
            print("Student deleted successfully!")
        else:
            print("Student not found!")

        conn.close()

    except ValueError:
        print("Please enter a valid number!")


# Main application
def main():
    create_database()

    conn = connect_db()
    cursor = conn.cursor()

    cursor.execute("SELECT COUNT(*) FROM admins")
    admin_count = cursor.fetchone()[0]

    conn.close()

    if admin_count == 0:
        print("\nCreate Admin Account")
        register_admin()

    print("\nAdmin Login")

    if not login():
        return

    while True:
        print("\n===== STUDENT MANAGEMENT SYSTEM =====")
        print("1. Add Student")
        print("2. View Students")
        print("3. Delete Student")
        print("4. Exit")

        choice = input("Enter your choice: ")

        if choice == "1":
            add_student()

        elif choice == "2":
            view_students()

        elif choice == "3":
            delete_student()

        elif choice == "4":
            print("Application closed!")
            break

        else:
            print("Invalid choice!")


if __name__ == "__main__":
    main()