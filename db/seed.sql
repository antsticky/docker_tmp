INSERT INTO my_schema.users (username, email) VALUES
('alice', 'alice@example.com'),
('bob', 'bob@example.com');

INSERT INTO my_schema.posts (user_id, title, content) VALUES
(1, 'Welcome Post', 'Hello world! This is Alice.'),
(2, 'Bob’s Thoughts', 'Just sharing some ideas here.');