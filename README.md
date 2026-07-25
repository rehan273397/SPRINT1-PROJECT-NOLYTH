# SPRINT1-PROJECT-NOLYTH
SPRINT 1 PROJECT
# Task Manager API & UI

A full-stack Task Manager application built with Python, featuring a FastAPI backend, Streamlit frontend, SQLite database, JWT authentication, and complete CRUD functionality.

---

## Project Overview

This project is a task management application where users can:

- Create an account
- Log in securely
- Create tasks
- View their tasks
- Mark tasks as completed
- Delete tasks

The application uses a separate frontend and backend architecture.

---

## Application Architecture

```text
                    ┌─────────────────────┐
                    │       USER          │
                    └──────────┬──────────┘
                               │
                               ▼
                    ┌─────────────────────┐
                    │   STREAMLIT UI      │
                    │     FRONTEND        │
                    └──────────┬──────────┘
                               │
                         HTTP Requests
                               │
                               ▼
                    ┌─────────────────────┐
                    │      FASTAPI        │
                    │      BACKEND        │
                    └──────────┬──────────┘
                               │
                               ▼
                    ┌─────────────────────┐
                    │     SQLALCHEMY      │
                    │        ORM          │
                    └──────────┬──────────┘
                               │
                               ▼
                    ┌─────────────────────┐
                    │       SQLITE        │
                    │      DATABASE       │
                    └─────────────────────┘
