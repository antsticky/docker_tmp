# Minimal docker example for (db-API-Web)

## Key Features
Automatic Web refresh for db change

![](./doc/auto_refresh_demo.gif)

## Docker Rebuild

```sh
docker-compose down -v
docker-compose build --no-cache
docker-compose up
```

## DB Cheat Sheet

```sql
INSERT INTO my_schema.users (username, email)
VALUES ('testuse22s3r', 'testuse2d23r@example.com');

DELETE FROM my_schema.users
WHERE username = 'testuse22s3r' AND email = 'testuse2d23r@example.com';


UPDATE my_schema.users
SET username = 'newname', email = 'newemail@example.com'
WHERE id = 1;

SELECT * from my_schema.banks;
```
