# CRUD User Management System

A menu-driven Python application that communicates with a REST API to perform CRUD operations using the JSONPlaceholder API.

## Features

- Create new users
- View all registered users
- Search for a user by ID
- Replace user information
- Update a user's email address
- Delete users with confirmation
- Input validation
- HTTP status code handling
- Connection error handling
- Request timeouts

## Technologies Used

- Python
- Requests library
- REST API
- JSON
- JSONPlaceholder

## Project Structure

```text
CRUD_User_Management/
├── main.py
├── config.py
├── create_user.py
├── view_users.py
├── search_user.py
├── replace_user.py
├── update_user.py
├── delete_user.py
├── requirements.txt
└── README.md
```

## Installation

Install the required dependency:

```bash
pip install -r requirements.txt
```

Run the application:

```bash
python main.py
```

## Project Purpose

I developed this project to improve my understanding of REST APIs, HTTP methods, exception handling, input validation and modular programming in Python.

## Limitations

This project uses JSONPlaceholder, a testing API that simulates creating, updating and deleting users without permanently storing changes.

## Author

Richard Shima Setlale