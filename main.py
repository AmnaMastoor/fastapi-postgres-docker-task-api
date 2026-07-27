from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from database import (
    initialize_database,
    get_all_tasks,
    get_task_by_id,
    create_task,
    update_task,delete_task
)
from fastapi.responses import JSONResponse



app = FastAPI()

# Runs once when the application starts
initialize_database()

class Task(BaseModel):
    title: str
    done: bool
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
@app.post("/tasks", status_code=201)
def add_task(task: Task):

    if not task.title.strip():
        raise HTTPException(
            status_code=400,
            detail="Title is required"
        )

    return create_task(task.title, task.done)

@app.put("/tasks/{task_id}")
def edit_task(task_id: int, task: Task):

    updated_task = update_task(
        task_id,
        task.title,
        task.done
    )

    if updated_task is None:
        return JSONResponse(
            status_code=404,
            content={"error": "Task not found"}
        )

    return updated_task
@app.delete("/tasks/{task_id}")
def remove_task(task_id: int):

    deleted = delete_task(task_id)

    if not deleted:
        return JSONResponse(
            status_code=404,
            content={"error": "Task not found"}
        )

    return {
        "message": "Task deleted successfully"
    }