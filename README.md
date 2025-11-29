# 📝 Python To-Do Task Manager (CLI Application)

A simple and user-friendly *Command-Line To-Do Task Manager* built using Python.  
This application allows users to add, view, update, delete, and manage tasks with automatic JSON storage.

---

## 📌 Features

### ✅ Add Task
- Add a task with:
  - Title  
  - Description  
  - Category (Work, Personal, Urgent, etc.)

### 📋 View Tasks
- Displays all tasks in a clean, numbered format  
- Shows:
  - Task Title  
  - Description  
  - Category  
  - Status (Completed / Not Completed)

### ✔ Mark Task as Completed
- Mark any task as done

### 🗑 Delete Task
- Remove a task permanently using its number

### 💾 Auto Save
- Tasks are saved in tasks.json  
- File is created automatically when the first task is added

---

## 📂 Project Structure

todo_app/ │── todo.py          # Main Python script │── tasks.json       # Auto-created JSON data file └── README.md        # Project documentation

---

## 🚀 How to Run This Project

### 1️⃣ Step 1: Install Python  
Ensure Python 3.x is installed.

Check:
bash
python --version


---

2️⃣ Step 2: Open Terminal / Command Prompt in your project folder

cd path/to/todo_app


---

3️⃣ Step 3: Run the program

python todo.py

You will see:

===== PERSONAL TO-DO LIST =====
1. Add Task
2. View Tasks
3. Mark Task as Completed
4. Delete Task
5. Exit


---

🗂 JSON Storage Format

The application automatically creates tasks.json after your first task is added.

A sample file looks like:

[
  {
    "title": "Study Python",
    "description": "Practice loops and functions",
    "category": "Education",
    "completed": false
  }
]


---

🧪 Testing the Application

Test the following functions:

✔ Add multiple tasks

✔ View all tasks

✔ Mark a task as completed

✔ Delete a task

✔ Exit and reopen the program

✔ Ensure tasks persist in tasks.json


---

🛠 Requirements

Python 3.x

No external libraries required

Works in Windows, Mac, and Linux



---

🚀 Future Enhancements

You can extend your project by adding:

🔹 Colored terminal UI

🔹 Due dates for tasks

🔹 Priority levels (High/Medium/Low)

🔹 Search tasks by category

🔹 Export tasks to PDF

🔹 Convert to GUI using Tkinter

🔹 Convert to a website using Flask/Django

🔹 Create a Windows EXE file



---

👩‍💻 Author

M. Vijishalini
B.E. Computer Science and Engineering
