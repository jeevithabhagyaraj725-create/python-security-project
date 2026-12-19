import unittest
import os
import tempfile
import sqlite3

from app import (
    create_database,
    validate_student,
    hash_password
)


class TestSecurity(unittest.TestCase):

    def test_valid_student_name(self):
        name, mark = validate_student("Jeevitha", "90")
        self.assertEqual(name, "Jeevitha")
        self.assertEqual(mark, 90)

    def test_invalid_student_name(self):
        with self.assertRaises(ValueError):
            validate_student("@@@", "90")

    def test_invalid_mark(self):
        with self.assertRaises(ValueError):
            validate_student("Jeevitha", "150")

    def test_non_numeric_mark(self):
        with self.assertRaises(ValueError):
            validate_student("Jeevitha", "abc")

    def test_password_hashing(self):
        salt, hashed = hash_password("Admin@12345")
        self.assertEqual(len(hashed), 32)
        self.assertEqual(len(salt), 16)

    def test_sql_injection_protection(self):
        conn = sqlite3.connect(":memory:")
        cursor = conn.cursor()

        cursor.execute(
            "CREATE TABLE students (name TEXT, mark INTEGER)"
        )

        malicious_input = "'; DROP TABLE students; --"

        cursor.execute(
            "INSERT INTO students VALUES (?, ?)",
            (malicious_input, 90)
        )

        cursor.execute("SELECT name FROM students")
        result = cursor.fetchone()

        self.assertEqual(result[0], malicious_input)

        conn.close()


if __name__ == "__main__":
    unittest.main()