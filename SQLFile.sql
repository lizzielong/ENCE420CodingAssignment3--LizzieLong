/* 
Part 1: Database Setup & Basic Queries

1. Create a database named SchoolDB.

2. Create two tables: 
	- Students with columns: student_id, name, age, major.
	- Courses with columns: course_id, course_name, credits.
	- student_id, course_id should be primary keys 
    
3. Insert at least 5 students and 3 courses into the tables.
	- Write queries to:
		- Retrieve all students.
        - Find students older than 20.
        - List all courses with credits greater than 3.
*/
-- 1.) Create database
DROP DATABASE schooldb;
CREATE DATABASE IF NOT EXISTS schooldb;
USE schooldb;

-- 2.) Create 2 tables (students and courses)
CREATE TABLE students (
	student_id INT AUTO_INCREMENT PRIMARY KEY,
    -- MySQL will automatically generate the next number for student_id when a new row is inserted
    -- PRIMARY KEY: unique identifier for each row, cannot be NULL
	name VARCHAR(50) NOT NULL,
    age INT,
    major VARCHAR(50) NOT NULL
);

CREATE TABLE courses(
	course_id INT AUTO_INCREMENT PRIMARY KEY,
    course_name VARCHAR(50) NOT NULL,
    credits INT NOT NULL
);

-- 3.) Insert 5 students and 3 courses into the tables & write queries
INSERT INTO students (name, age, major)
-- Leaving out student_id because it will automatically populate as rows are added
VALUES
	('Lizzie Long', 21, 'Computer Engineering'),
    ('Sam Quiambao', 21, 'Communications'),
    ('Reese Finley', 21, 'Health Care'),
    ('Ryan Stansell', 21, 'Nursing'),
    ('Ada Dooley', 21, 'HDFS');
    
INSERT INTO courses (course_name, credits)
VALUES
	('ENCE 410', 3),
    ('CHR 305', 3),
    ('Digital Media', 2),
    ('Medicine', 4);
    
/*
Part 2: Relationships with Keys

5. Create an Enrollments table with columns: enrollment_id, student_id, course_id, grade.
	- Add a foreign key for student_id referencing Students.
    - Add a foreign key for course_id referencing Courses.

6. Insert at least 5 enrollment records.

7. Write queries to:
	- List all students with the courses they are enrolled in.
    - Show all students who got grade 'A' in any course.
    - Count how many students are enrolled in each course.
*/

-- 5.) Create Enrollments table
CREATE TABLE enrollments (
	enrollment_id INT AUTO_INCREMENT PRIMARY KEY,
    student_id INT NOT NULL, 
    course_id INT NOT NULL, 
    grade CHAR(1) NOT NULL,
    FOREIGN KEY (student_id) REFERENCES students(student_id),
    FOREIGN KEY (course_id) REFERENCES courses(course_id)
    -- Foreign keys keep data consistent, Every student_id or course_id in enrollement table must already be present in students and courses table
);

-- 6.) Insert 5 enrollment records
INSERT INTO enrollments (student_id, course_id, grade)
VALUES 
	(2, 3, 'B'),
    (2, 2, 'A'),
    (1, 1, 'B'),
    (3, 2, 'A'),
    (4, 4, 'B'),
    (5, 2, 'A');
    

