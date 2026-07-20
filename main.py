from fastapi import FastAPI
from database import initialize_database

app = FastAPI()

# Runs once when the application starts
initialize_database()


@app.get("/")
def home():
    return {
        "message": "Task API is running!"
    }