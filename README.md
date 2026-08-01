# 🚀 Courses API - FastAPI + SQLAlchemy

A REST API built with **FastAPI**, using **Asynchronous SQLAlchemy** and **PostgreSQL**, created to practice modern backend development concepts.

This project implements a complete CRUD for courses, following a layered architecture and applying clean code organization and best practices.

---

## 🛠 Technologies

- Python 3.x
- FastAPI
- SQLAlchemy (Async)
- AsyncPG
- PostgreSQL
- Pydantic
- Docker / Docker Compose
- Uvicorn

---

## 📂 Project Structure

```text
.
├── api/
│   └── v1/
│       ├── api.py
│       └── endpoints/
│           └── curso.py
│
├── core/
│   ├── configs.py
│   ├── database.py
│   └── deps.py
│
├── models/
│   ├── __all_models.py
│   └── curso_model.py
│
├── schemas/
│   └── curso_schema.py
│
├── criar_tabelas.py
├── docker-compose.yml
├── main.py
└── requirements.txt
```

---

## 📌 Features

- ✅ Complete Course CRUD
- ✅ PostgreSQL database
- ✅ Asynchronous SQLAlchemy
- ✅ Data validation with Pydantic
- ✅ Dependency Injection with FastAPI
- ✅ Layered architecture
- ✅ API versioning (`/api/v1`)
- ✅ Dockerized PostgreSQL database

---

## 📖 Endpoints

| Method | Endpoint | Description |
|--------|----------|-------------|
| GET | `/api/v1/cursos` | Retrieve all courses |
| GET | `/api/v1/cursos/{id}` | Retrieve a course by ID |
| POST | `/api/v1/cursos` | Create a new course |
| PUT | `/api/v1/cursos/{id}` | Update a course |
| DELETE | `/api/v1/cursos/{id}` | Delete a course |

---

## ▶ Getting Started

### Clone the repository

```bash
git clone https://github.com/julionxp/api_cursos.git
```

---

### Install dependencies

```bash
pip install -r requirements.txt
```

---

### Start PostgreSQL

```bash
docker-compose up -d
```

---

### Create the database tables

```bash
python criar_tabelas.py
```

---

### Run the API

```bash
python main.py
```

or

```bash
uvicorn main:app --reload
```

---

## 📚 Concepts Covered

- REST API development
- Layered architecture
- FastAPI project organization
- SQLAlchemy ORM
- AsyncEngine
- AsyncSession
- Session Factory
- Dependency Injection
- Models
- Schemas
- CRUD operations
- Object Relational Mapping (ORM)
- Docker
- PostgreSQL
- API versioning

---

## 🔄 Application Flow

```text
Client

   │

   ▼

FastAPI

   │

   ▼

Endpoint

   │

   ▼

Schema (Pydantic)

   │

   ▼

Model (SQLAlchemy)

   │

   ▼

PostgreSQL

   │

   ▼

Response to the client
```

---

## 📌 Next Steps

This project is still under development.

Planned features:

- 🔐 JWT Authentication
- 👤 User-based Authorization
- 📄 Pagination
- 🔎 Search Filters
- 📑 Improved API Documentation
- 🧪 Automated Tests
- ☁ Application Deployment

---

## 🎯 Project Goal

This project was developed as part of my backend development studies using FastAPI and SQLAlchemy, focusing on understanding the entire process of building REST APIs, from project structure to asynchronous database communication.

The goal is to gradually enhance the project by adding authentication, authorization, automated testing, and deployment, bringing it closer to a production-ready application.