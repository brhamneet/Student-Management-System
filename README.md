# Student Management System

A beginner-friendly Student Management System developed using Python and MySQL. This application allows users to manage student records through a simple menu-driven interface.

## Features

- Add new student records
- View all students
- Search students by ID
- Update student information
- Delete student records
- Validate student age
- Validate email addresses
- Handle database errors
- MySQL database connectivity

## Technologies Used

- Python
- MySQL
- MySQL Connector
- Python Dotenv
- Visual Studio Code

## Project Structure

```text
Student_Management_System/
│
├── main.py
├── database.py
├── README.md
├── requirements.txt
├── .env
└── .gitignore
```

## Database Structure

Database name: `student_management`

Table name: `students`

| Column | Data Type |
|---|---|
| student_id | INT, Primary Key, Auto Increment |
| name | VARCHAR(100) |
| age | INT |
| course | VARCHAR(100) |
| email | VARCHAR(100), Unique |

## Installation and Setup

1. Install Python and MySQL.
2. Clone or download this project.
3. Open the project folder in VS Code.
4. Create and activate a virtual environment.
5. Install the required packages:

```bash
pip install -r requirements.txt
```

6. Create a `.env` file and configure your local database credentials:

```text
DB_HOST=localhost
DB_USER=root
DB_PASSWORD=your_mysql_password
DB_NAME=student_management
DB_PORT=3306
```

7. Create the database and students table in MySQL.
8. Run the application:

```bash
python main.py
```

## How to Use

Run the application and select an option from the main menu:

1. Add Student
2. View All Students
3. Search Student
4. Update Student
5. Delete Student
6. Exit

## Learning Outcomes

Through this project, I practised:

- Python functions and loops
- Exception handling
- Input validation
- SQL queries
- MySQL database connectivity
- CRUD operations
- Organising a Python project

## Author

BCA Graduate | Python and MySQL Learner

## Project Status

Version 1.0 – Basic Student Management System completed.

## Application Screenshot

![Student Management System Main Menu](screenshots/main-menu.png)
