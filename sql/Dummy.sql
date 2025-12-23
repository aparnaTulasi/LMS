INSERT INTO users (name, email, role)
VALUES ('Test Student', 'student@test.com', 'student');

INSERT INTO courses (title, description)
VALUES ('Python Basics', 'Intro course');

INSERT INTO enrollments (user_id, course_id)
VALUES (1, 1);
