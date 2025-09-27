Student–Course Manager (Python + MySQL)
=======================================

Simple menu app to manage Students, Courses, and Enrollments using Python and MySQL.


PREREQUISITES
-------------
- Python 3.8+ installed (verify with: py --version or python --version)
- MySQL Server running locally (you should be able to log in as root or another user)
- (Optional) MySQL Workbench to run SQL and inspect tables


1) CREATE THE DATABASE AND TABLES (run in MySQL Workbench)
-----------------------------------------------------------
Open a new SQL tab and execute:

CREATE DATABASE IF NOT EXISTS SchoolDB;
USE SchoolDB;

CREATE TABLE IF NOT EXISTS Students (
  student_id INT AUTO_INCREMENT PRIMARY KEY,
  name VARCHAR(50) NOT NULL,
  age INT,
  major VARCHAR(50) NOT NULL
);

CREATE TABLE IF NOT EXISTS Courses (
  course_id INT AUTO_INCREMENT PRIMARY KEY,
  course_name VARCHAR(100) NOT NULL,
  credits INT NOT NULL
);

CREATE TABLE IF NOT EXISTS Enrollments (
  enrollment_id INT AUTO_INCREMENT PRIMARY KEY,
  student_id INT NOT NULL,
  course_id INT NOT NULL,
  grade CHAR(2),
  FOREIGN KEY (student_id) REFERENCES Students(student_id),
  FOREIGN KEY (course_id)  REFERENCES Courses(course_id)
);

Quick check:
USE SchoolDB;
SHOW TABLES;        -- should list Students, Courses, Enrollments
DESCRIBE Students;  -- verify columns


2) CONFIGURE THE PYTHON APP (app.py)
------------------------------------
At the top of app.py, set your MySQL credentials (example):

DB = {
    "host": "localhost",
    "user": "root",
    "password": "YOUR_PASSWORD",
    "database": "SchoolDB",
    "port": 3306
}

Note: The SQL above creates capitalized table names (Students, Courses, Enrollments). The Python code expects those exact names. Keep them consistent (or adjust the queries in app.py).


3) SET UP PYTHON ENVIRONMENT AND INSTALL THE DRIVER
---------------------------------------------------
Windows (PowerShell or VS Code Terminal):

# (optional) create a virtual environment
py -3 -m venv .venv
# allow activation for this session if blocked
Set-ExecutionPolicy -Scope Process -ExecutionPolicy Bypass
# activate the venv
. .venv\Scripts\Activate.ps1

# install the MySQL connector into this venv
python -m pip install --upgrade pip
python -m pip install mysql-connector-python

If "py" is not recognized, use "python" instead of "py" in the commands above.

VS Code tip: Press Ctrl+Shift+P → "Python: Select Interpreter" → choose the one in your project (.venv\Scripts\python.exe).


4) RUN THE APP
--------------
From the folder containing app.py (with venv active if you created one):

python app.py

Expected menu:

--- Student-Course Management ---
1) Add Student
2) Add Course
3) Enroll Student in Course
4) Show Student’s Enrollments
5) Exit


5) QUICK DEMO
-------------
1) Add Course → e.g., "Database Systems", credits 3
2) Add Student → e.g., "Sam Quiambao", age 20, major "Computer Science"
3) Enroll Student in Course → pick the shown IDs
4) Show Student’s Enrollments → confirm name, course, and grade


6) TROUBLESHOOTING
------------------
- ModuleNotFoundError: No module named 'mysql'
  → Install the driver inside the active environment:
     python -m pip install mysql-connector-python

- Unknown database 'SchoolDB'
  → Create it first in Workbench (Step 1) OR change DB["database"] in app.py.

- Table 'Students' (or 'Courses'/'Enrollments') doesn’t exist
  → Ensure you created tables exactly as shown and names/capitalization match the Python queries.

- Access denied for user / authentication error
  → Verify DB["user"] and DB["password"], confirm you can log in with MySQL Workbench.

- Can’t connect to MySQL server
  → Start the MySQL service (Windows Services → start "MySQL80" or similar). Default port is 3306.

- pip not recognized (Windows)
  → Use: py -m pip install <package>   OR   python -m pip install <package>
  → If needed: py -m ensurepip --upgrade


