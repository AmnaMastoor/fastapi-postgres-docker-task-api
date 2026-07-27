CREATE TABLE IF NOT EXISTS tasks (
    id SERIAL PRIMARY KEY,
    title TEXT NOT NULL,
    done BOOLEAN NOT NULL DEFAULT FALSE
);

INSERT INTO tasks (title, done)
SELECT 'Learn FastAPI', FALSE
WHERE NOT EXISTS (SELECT 1 FROM tasks);

INSERT INTO tasks (title, done)
SELECT 'Study PostgreSQL', FALSE
WHERE NOT EXISTS (
    SELECT 1 FROM tasks WHERE title='Study PostgreSQL'
);

INSERT INTO tasks (title, done)
SELECT 'Build Docker App', TRUE
WHERE NOT EXISTS (
    SELECT 1 FROM tasks WHERE title='Build Docker App'
);