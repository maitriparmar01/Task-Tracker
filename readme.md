# Task CRUD API

A simple Task CRUD REST API built using FastAPI. Student records are stored in an in-memory list.

## Features

* Create a Task
* Get all Tasks
* Get a task by ID
* Update a task
* Delete a task

## Technologies

* Python
* FastAPI
* Uvicorn
* Pydantic

## Requirements

* Python installed on your system

## Installation

Install the required packages:

```bash
pip install -r requirements.txt
```

## How to Run

Start the application using:

```bash
uvicorn main:app --reload
```

Open the interactive API documentation at:

http://127.0.0.1:8000/docs

**Note:** Task data is stored in memory and resets when the application restarts.
