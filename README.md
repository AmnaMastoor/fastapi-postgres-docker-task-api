# Task API with SQLite

## Overview

This project is a simple Task Management API built with FastAPI and SQLite. It demonstrates CRUD operations and persistent data storage using a lightweight SQL database.

## Why SQLite?

SQLite was chosen because it is lightweight, serverless, easy to set up, and perfect for small projects and learning SQL. It stores all data in a single file, making development simple without requiring a separate database server.

## Database Location

The database file is stored in the project root as:

```
tasks.db
```

It is automatically created when the application starts for the first time.

## How to Run

1. Clone the repository.
2. Create and activate a virtual environment.
3. Install dependencies:

```bash
pip install -r requirements.txt
```

4. Start the FastAPI server:

```bash
uvicorn main:app --reload
```

5. Open your browser:

* API: `http://127.0.0.1:8000`
* Swagger Docs: `http://127.0.0.1:8000/docs`

## Database Screenshot

Add a screenshot of your SQLite viewer here.

Example:

```
/database_viewer.png
```

## Example SQL Query

```sql
SELECT * FROM tasks;
```

## Features

* Create tasks
* Read all tasks
* Read a task by ID
* Update tasks
* Delete tasks
* Persistent SQLite database
* Automatic database initialization on startup
