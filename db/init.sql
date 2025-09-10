CREATE SCHEMA my_schema;


CREATE TABLE my_schema.users (
    id SERIAL PRIMARY KEY,
    username VARCHAR(50) NOT NULL,
    email VARCHAR(100) UNIQUE NOT NULL
);

CREATE TABLE my_schema.posts (
    id SERIAL PRIMARY KEY,
    user_id INTEGER REFERENCES my_schema.users(id),
    title VARCHAR(100),
    content TEXT,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);
