# FastAPI CRUD App

A simple **CRUD (Create, Read, Update, Delete)** application built using **FastAPI** and **SQLAlchemy**, with **SQLite** as the database. This project was built as a learning exercise to understand how FastAPI works with databases.

## Features

- Create a new employee
- Get all employees
- Get a single employee by ID
- Update an employee's details
- Delete an employee

## Tech Stack

- **FastAPI** – Web framework for building APIs
- **SQLAlchemy** – ORM for database interactions
- **SQLite** – Lightweight database
- **Pydantic** – Data validation
- **Uvicorn** – ASGI server to run the app

## Project Structure

```
crud-app/
│
├── main.py        # API routes (endpoints)
├── models.py       # SQLAlchemy database models
├── schemas.py      # Pydantic schemas for request/response validation
├── crud.py         # Database CRUD logic
├── database.py     # Database connection setup
└── requirements.txt
```

## Installation & Setup

1. **Clone the repository**
   ```bash
   git clone https://github.com/Asthag0yal/Fastapi-crud--app.git
   cd Fastapi-crud--app
   ```

2. **Create a virtual environment** (optional but recommended)
   ```bash
   python -m venv venv
   venv\Scripts\activate   # On Windows
   ```

3. **Install dependencies**
   ```bash
   pip install fastapi uvicorn sqlalchemy "pydantic[email]"
   ```

4. **Run the application**
   ```bash
   uvicorn main:app --reload
   ```

5. **Open API docs in your browser**
   ```
   http://127.0.0.1:8000/docs
   ```

## API Endpoints

| Method | Endpoint              | Description           |
|--------|-----------------------|------------------------|
| POST   | `/employees`          | Create a new employee |
| GET    | `/employees`          | Get all employees      |
| GET    | `/employees/{emp_id}` | Get a single employee  |
| PUT    | `/employees/{emp_id}` | Update an employee     |
| DELETE | `/employees/{emp_id}` | Delete an employee     |

## What I Learned

- Setting up FastAPI with SQLAlchemy
- Creating database models and Pydantic schemas
- Building CRUD operations
- Testing APIs using Swagger UI
- Using Git and GitHub to version control and push a project

## Author

**Astha Goyal**
