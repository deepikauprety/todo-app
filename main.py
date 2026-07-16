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

# Main Window
window = QWidget()
window.setWindowTitle("To-Do App")
window.resize(400, 400)

# Widgets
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

# Task List
task_list = QListWidget()


def load_tasks():
    task_list.clear()

    tasks = get_tasks()

    for task in tasks:
        text = f"{task[0]} | {task[1]} | {task[2]} | {task[3]}"
        task_list.addItem(text)


# Function to save task
def save_task():
    task = task_input.text().strip()
    deadline = deadline_input.date().toString("yyyy-MM-dd")
    priority = priority_input.currentText()

    # Validate input
    if not task:
        QMessageBox.warning(window, "Input Error", "Task cannot be empty.")
        return

    # Save task
    add_task(task, deadline, priority)

    # Clear input field
    task_input.clear()

    # Refresh task list
    load_tasks()

    # Success message
    QMessageBox.information(window, "Success", "Task added successfully!")


# Connect button
add_button.clicked.connect(save_task)

# Layout
layout = QVBoxLayout()

layout.addWidget(task_label)
layout.addWidget(task_input)

layout.addWidget(deadline_label)
layout.addWidget(deadline_input)

layout.addWidget(priority_label)
layout.addWidget(priority_input)

layout.addWidget(add_button)

layout.addWidget(QLabel("Tasks"))
layout.addWidget(task_list)

window.setLayout(layout)

# Load existing tasks
load_tasks()

# Show window
window.show()

# Run application
sys.exit(app.exec())