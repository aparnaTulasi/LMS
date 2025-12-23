CREATE TABLE users (
    id SERIAL PRIMARY KEY,
    name VARCHAR(150),
    email VARCHAR(150) UNIQUE,
    role VARCHAR(50),   -- student / admin / faculty
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);
