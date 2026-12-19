Python Security Enhancement Project

Project Name

Secure Student Record Manager

Objective

To improve Python application security by identifying and preventing common security vulnerabilities.

Technologies Used

- Python
- SQLite Database
- Visual Studio Code
- Python Unittest

Security Features

1. Password Hashing: Uses PBKDF2-HMAC-SHA256 to securely hash passwords.
2. Random Salt: Uses a unique random salt for password security.
3. SQL Injection Prevention: Uses parameterized SQL queries.
4. Input Validation: Validates student names and marks.
5. Secure Authentication: Provides admin registration and login.
6. Password Verification: Uses secure password comparison.

Project Features

- Add student records.
- View student records.
- Delete student records.
- Admin login authentication.
- Store records using SQLite database.

Testing

The project includes 6 unit tests using Python's unittest framework.

To run the tests:

python -m unittest -v test_app.py

How to Run

1. Install Python.
2. Open the project folder in VS Code.
3. Run the following command:

python app.py

Project Files

- "app.py" – Main application.
- "test_app.py" – Unit testing file.
- "README.md" – Project documentation.

Conclusion

This project demonstrates important Python security practices, including password hashing, input validation, secure authentication, and SQL injection prevention.
