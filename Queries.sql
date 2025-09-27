
SELECT * 
FROM students
;
-- ----------------------------------

SELECT name
FROM students
WHERE age > 20
;
-- ----------------------------------

SELECT course_name
FROM courses
WHERE credits > 3
;
-- ----------------------------------

SELECT 
	students.student_id, 
    students.name AS student_name, 
    courses.course_name
FROM students
JOIN enrollments ON students.student_id = enrollments.student_id
JOIN courses ON enrollments.course_id = courses.course_id
;
-- -----------------------------------

SELECT s.student_id, s.name AS student_name
FROM students s
JOIN enrollments e ON s.student_id = e.student_id
JOIN courses c ON e.course_id = c.course_id
WHERE e.grade = 'A';
;
-- -------------------------------------

SELECT c.course_name, COUNT(e.student_id) AS count_students
FROM courses c
LEFT JOIN enrollments e ON c.course_id = e.course_id
GROUP BY c.course_id, c.course_name;
;