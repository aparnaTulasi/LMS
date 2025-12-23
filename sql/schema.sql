-- USERS
CREATE TABLE users (
    id SERIAL PRIMARY KEY,
    email VARCHAR(150) UNIQUE NOT NULL,
    password VARCHAR(255),
    role VARCHAR(50),
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

-- STUDENT PROFILE
CREATE TABLE students (
    id SERIAL PRIMARY KEY,
    user_id INT REFERENCES users(id),
    first_name VARCHAR(100),
    last_name VARCHAR(100),
    phone VARCHAR(20),
    course VARCHAR(100),
    batch VARCHAR(50),
    trainer VARCHAR(100),
    duration VARCHAR(50),
    timing VARCHAR(50),
    mode VARCHAR(50),
    admission_date DATE,
    fees_total NUMERIC,
    fees_paid NUMERIC,
    attendance INT,
    progress INT
);

-- COURSES
CREATE TABLE courses (
    id SERIAL PRIMARY KEY,
    title VARCHAR(200),
    description TEXT
);

-- ASSIGNMENTS
CREATE TABLE assignments (
    id SERIAL PRIMARY KEY,
    course_id INT REFERENCES courses(id),
    title VARCHAR(200),
    due_date DATE
);

-- RESULTS
CREATE TABLE results (
    id SERIAL PRIMARY KEY,
    user_id INT REFERENCES users(id),
    course VARCHAR(100),
    instructor VARCHAR(100),
    score INT,
    status VARCHAR(50)
);

-- PAYMENTS
CREATE TABLE payments (
    id SERIAL PRIMARY KEY,
    user_id INT REFERENCES users(id),
    amount NUMERIC,
    method VARCHAR(50),
    paid_on DATE
);

-- ATTENDANCE
CREATE TABLE attendance (
    id SERIAL PRIMARY KEY,
    user_id INT REFERENCES users(id),
    date DATE,
    status VARCHAR(20)
);
