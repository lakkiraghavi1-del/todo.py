📝 To-Do Manager Using Python

📌 Project Description

The To-Do Manager is a simple Python-based application used to manage daily tasks. It allows users to add, view, complete, and delete tasks. All tasks are stored in a JSON file so that data is saved even after closing the application.

🚀 Features

- Add new tasks.
- View all tasks.
- Set due dates for tasks.
- Mark tasks as completed.
- Delete tasks.
- Automatically save tasks in a JSON file.
- Validate due dates.
- Handle missing or damaged data files.

🛠️ Technologies Used

- Python
- JSON
- OS Module
- Regular Expressions (RE)
- Dataclasses

📂 Project Structure

To-Do-Manager/
│
├── todo.py
├── tasks.json
└── README.md

⚙️ How to Run the Project

Step 1: Install Python on your system.

Step 2: Download or clone this repository.

Step 3: Open the project folder in VS Code.

Step 4: Run the following command:

python todo.py

💻 Available Commands

Command| Description
"add"| Add a new task
"list"| Display all tasks
"done <id>"| Mark a task as completed
"delete <id>"| Delete a task
"quit"| Exit the application

📸 Sample Output

Commands: add, list, done <id>, delete <id>, quit

> add
Title: Complete Python Project
Due date (YYYY-MM-DD, Enter to skip): 2026-12-31
Added task 1.

> list
[ ] 1. Complete Python Project (due: 2026-12-31)

> done 1
Task 1 marked as done.

> list
[x] 1. Complete Python Project (due: 2026-12-31)

> quit
Goodbye!

🎯 Objective

The main objective of this project is to understand Python programming concepts, file handling, JSON storage, functions, data validation, and exception handling.

👩‍💻 Conclusion

This project helps users organize their daily activities efficiently and improves practical knowledge of Python programming.
