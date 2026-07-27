# Task API

A RESTful Task Management API built with **FastAPI** and **PostgreSQL**, containerized using **Docker** and orchestrated with **Docker Compose**.

## Features

- Create, Read, Update and Delete (CRUD) tasks
- PostgreSQL database
- Dockerized application
- Docker Compose for running the application and database together
- Environment variable configuration using `.env`
- Persistent database storage using Docker volumes
- Interactive API documentation with Swagger UI

---

## Tech Stack

- FastAPI
- PostgreSQL
- Psycopg
- Docker
- Docker Compose
- Python 3.13

---

## Project Structure

```
TASKAPIDB/
│
├── main.py
├── database.py
├── Dockerfile
├── docker-compose.yml
├── requirements.txt
├── .env.example
├── README.md
└── sql/
    └── init.sql
```

---

## Setup

### 1. Clone the repository

```bash
git clone <your-repository-url>
cd TASKAPIDB
```

### 2. Create a `.env` file

Copy `.env.example` to `.env`.

Example:

```env
POSTGRES_USER=postgres
POSTGRES_PASSWORD=123456
POSTGRES_DB=taskdb
POSTGRES_HOST=db
POSTGRES_PORT=5432

DATABASE_URL=postgresql://postgres:123456@db:5432/taskdb
```

> **Note:** When running with Docker Compose, use `db` as the database host because it is the service name inside the Docker network.

---

## Running with Docker

Build and start the application:

```bash
docker compose up --build
```

To stop the application:

```bash
docker compose down
```

---

## Database Persistence

The PostgreSQL database uses a Docker volume:

```
postgres-data
```

This ensures that data is preserved even after restarting the containers.

To verify persistence:

1. Create a task.
2. Run:

```bash
docker compose down
```

3. Start again:

```bash
docker compose up
```

4. Verify the task still exists.

---

## API Documentation

Swagger UI:

```
http://localhost:8000/docs
```

ReDoc:

```
http://localhost:8000/redoc
```

---

## API Endpoints

| Method | Endpoint | Description |
|---------|----------|-------------|
| GET | `/tasks` | Get all tasks |
| GET | `/tasks/{id}` | Get task by ID |
| POST | `/tasks` | Create a task |
| PUT | `/tasks/{id}` | Update a task |
| DELETE | `/tasks/{id}` | Delete a task |

---

## Example Request

### Create Task

```json
{
  "title": "Learn Docker",
  "done": false
}
```

---

## Environment Variables

| Variable | Description |
|----------|-------------|
| POSTGRES_USER | PostgreSQL username |
| POSTGRES_PASSWORD | PostgreSQL password |
| POSTGRES_DB | Database name |
| POSTGRES_HOST | Database host |
| POSTGRES_PORT | Database port |
| DATABASE_URL | PostgreSQL connection string |

---

## Author

Amna Mastoor