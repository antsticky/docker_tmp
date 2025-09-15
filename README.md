docker-compose down -v
docker-compose build --no-cache
docker-compose up


INSERT INTO my_schema.users (username, email)
VALUES ('testuse22s3r', 'testuse2d23r@example.com');

DELETE FROM my_schema.users
WHERE username = 'testuse22s3r' AND email = 'testuse2d23r@example.com';


UPDATE my_schema.users
SET username = 'newname', email = 'newemail@example.com'
WHERE id = 1;


select * from my_schema.banks;



http://localhost:8000/processes/id,process_name
http://localhost:8000/banks/id,bank_name
http://localhost:8000/banks/15/processes