from fastapi import FastAPI
from database import (
    initialize_database,
    get_all_tasks,
    get_task_by_id
)
from fastapi.responses import JSONResponse



app = FastAPI()

# Runs once when the application starts
initialize_database()


@app.get("/")
def home():
    return {
        "message": "Task API is running!"
    }

@app.get("/tasks")
def get_tasks():
    return get_all_tasks()

@app.get("/tasks/{task_id}")
def read_task(task_id: int):

    task = get_task_by_id(task_id)

    if task is None:
        return JSONResponse(
            status_code=404,
            content={"error": "Task not found"}
        )

    return task
