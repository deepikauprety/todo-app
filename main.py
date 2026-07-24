from database import add_task, get_tasks
import sys

from PyQt6.QtWidgets import (
    QApplication,
    QWidget,
    QLabel,
    QLineEdit,
    QDateEdit,
    QComboBox,
    QPushButton,
    QVBoxLayout,
    QListWidget,
    QMessageBox
)

from PyQt6.QtCore import QDate

app = QApplication(sys.argv)

# ---------------- Main Window ---------------- #

window = QWidget()
window.setWindowTitle("To-Do App")
window.resize(400, 400)

# ---------------- Input Widgets ---------------- #

task_label = QLabel("Task:")
task_input = QLineEdit()
task_input.setPlaceholderText("Enter your task")

deadline_label = QLabel("Deadline:")
deadline_input = QDateEdit()
deadline_input.setDate(QDate.currentDate())
deadline_input.setCalendarPopup(True)

priority_label = QLabel("Priority:")
priority_input = QComboBox()
priority_input.addItems(["Low", "Medium", "High"])

add_button = QPushButton("Add Task")

# ---------------- Task List ---------------- #

task_list = QListWidget()

# Shows the total number of tasks
task_count_label = QLabel("Total Tasks: 0")


def load_tasks():
    """Load all tasks from the database."""
    task_list.clear()

    tasks = get_tasks()

    for task in tasks:
        task_text = f"{task[0]} | {task[1]} | {task[2]} | {task[3]}"
        task_list.addItem(task_text)

    task_count_label.setText(f"Total Tasks: {len(tasks)}")


def clear_inputs():
    """Reset all input fields."""
    task_input.clear()
    deadline_input.setDate(QDate.currentDate())
    priority_input.setCurrentIndex(0)


def save_task():
    """Validate and save a new task."""
    task = task_input.text().strip()
    deadline = deadline_input.date().toString("yyyy-MM-dd")
    priority = priority_input.currentText()

    # Validate input
    if not task:
        QMessageBox.warning(
            window,
            "Input Error",
            "Task cannot be empty."
        )
        return

    # Save task to database
    add_task(task, deadline, priority)

    # Refresh UI
    clear_inputs()
    load_tasks()

    QMessageBox.information(
        window,
        "Success",
        "Task added successfully!"
    )


# ---------------- Signals ---------------- #

add_button.clicked.connect(save_task)

# Press Enter to add task
task_input.returnPressed.connect(save_task)

# ---------------- Layout ---------------- #

layout = QVBoxLayout()

layout.addWidget(task_label)
layout.addWidget(task_input)

layout.addWidget(deadline_label)
layout.addWidget(deadline_input)

layout.addWidget(priority_label)
layout.addWidget(priority_input)

layout.addWidget(add_button)

layout.addWidget(QLabel("Task List"))
layout.addWidget(task_count_label)
layout.addWidget(task_list)

window.setLayout(layout)

# ---------------- Start Application ---------------- #

load_tasks()

window.show()

sys.exit(app.exec())