import psycopg
import os
from dotenv import load_dotenv

load_dotenv()

DATABASE_URL = os.getenv("DATABASE_URL")


def get_connection():
    return psycopg.connect(DATABASE_URL)


def initialize_database():
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
CREATE TABLE IF NOT EXISTS tasks (
    id SERIAL PRIMARY KEY,
    title TEXT NOT NULL,
    done BOOLEAN NOT NULL
)
""")

    cursor.execute("SELECT COUNT(*) FROM tasks")
    count = cursor.fetchone()[0]

    if count == 0:
        sample_tasks = [
            ("Learn FastAPI", False),
            ("Study SQLite", False),
            ("Build Task API", True)
        ]

        cursor.executemany(
            "INSERT INTO tasks (title, done) VALUES (%s, %s)",
            sample_tasks
        )

    conn.commit()
    conn.close()



def get_all_tasks():
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("SELECT * FROM tasks")
    rows = cursor.fetchall()

    return [
    {
        "id": row[0],
        "title": row[1],
        "done": row[2]
    }
    for row in rows
]


def get_task_by_id(task_id):
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute(
        "SELECT * FROM tasks WHERE id = %s",
        (task_id,)
    )

    row = cursor.fetchone()
    conn.close()

    if row:
     return {
        "id": row[0],
        "title": row[1],
        "done": row[2]
    }




def create_task(title, done=False):
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute(
        """
        INSERT INTO tasks (title, done)
        VALUES (%s, %s)
        RETURNING id
        """,
        (title, done)
    )

    task_id = cursor.fetchone()[0]

    conn.commit()
    conn.close()

    return get_task_by_id(task_id)
def update_task(task_id, title, done):
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute(
        """
        UPDATE tasks
        SET title = %s, done = %s
        WHERE id = %s
        """,
        (title, done, task_id)
    )

    conn.commit()

    updated = cursor.rowcount

    conn.close()

    if updated == 0:
        return None

    return get_task_by_id(task_id)



def delete_task(task_id):
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute(
        "DELETE FROM tasks WHERE id = %s",
        (task_id,)
    )

    conn.commit()

    deleted = cursor.rowcount

    conn.close()

    return deleted > 0