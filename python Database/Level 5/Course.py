CREATE TABLE courses(
    course_id INT PRIMARY KEY,
    course_name VARCHAR(100)
);

ALTER TABLE students
ADD course_id INT,
ADD FOREIGN KEY(course_id)
REFERENCES courses(course_id);