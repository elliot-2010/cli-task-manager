# ✅ CLI Task Manager

A command-line task manager built with Python, designed for Linux users who love working in the terminal.

---

## 🚀 Features

- Add tasks from the terminal
- List all tasks with status
- Mark tasks as done
- Delete tasks
- Persistent storage with JSON — tasks survive after closing the terminal

---

## 📦 Installation

```bash
# Clone the repository
git clone git@github.com:elliot-2010/cli-task-manager.git

# Navigate to the project
cd cli-task-manager
```

---

## 🛠️ Usage

```bash
# Add a task
python3 main.py add "Learn Python"

# List all tasks
python3 main.py list

# Mark a task as done
python3 main.py done 1

# Delete a task
python3 main.py delete 1
```

---

## 📖 Example

```bash
$ python3 main.py add "Install Arch Linux"
$ python3 main.py add "Learn Python"
$ python3 main.py add "Build a CLI app"
$ python3 main.py list

[] 1 - Install Arch Linux
[] 2 - Learn Python
[] 3 - Build a CLI app

$ python3 main.py done 2
$ python3 main.py list

[] 1 - Install Arch Linux
[✓] 2 - Learn Python
[] 3 - Build a CLI app

$ python3 main.py delete 1
$ python3 main.py list

[✓] 2 - Learn Python
[] 3 - Build a CLI app
```

---

## 🗂️ Project Structure

```
cli-task-manager/
│
├── task.py          # Task class with type hints
├── taskManager.py   # TaskManager class — add, list, done, delete, save, load
├── main.py          # CLI interface — reads terminal arguments
├── data.json        # Persistent storage
└── README.md
```

---

## 🧠 Concepts Used

- Object-Oriented Programming — Classes and methods
- File I/O — JSON read/write
- Error Handling — try/except for empty or missing files
- Type Hints — clean and readable code
- Context Managers — safe file handling with `with`
- sys.argv — reading terminal arguments

---

## 👤 Author

**Elliot** — 15 y/o developer from Isfahan, Linux enthusiast, building real tools while learning Python.

---

## 📜 License

MIT
