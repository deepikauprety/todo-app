from database import add_task
import sys
from PyQt6.QtWidgets import (
    QApplication, QWidget, QLabel,
    QLineEdit, QDateEdit, QComboBox,
    QPushButton, QVBoxLayout QListWidget
)
from PyQt6.QtCore import QDate

app = QApplication(sys.argv)

# Main Window
window = QWidget()
window.setWindowTitle("To-Do App")
window.resize(400, 300)

# Widgets
task_label = QLabel("Task:")
task_input = QLineEdit()

deadline_label = QLabel("Deadline:")
deadline_input = QDateEdit()
deadline_input.setDate(QDate.currentDate())
deadline_input.setCalendarPopup(True)

priority_label = QLabel("Priority:")
priority_input = QComboBox()
priority_input.addItems(["Low", "Medium", "High"])

add_button = QPushButton("Add Task")

# Function to save task
def save_task():
    task = task_input.text()
    deadline = deadline_input.date().toString("yyyy-MM-dd")
    priority = priority_input.currentText()

    # Don't save empty tasks
    if task.strip() == "":
        return

    # Save task to database
    add_task(task, deadline, priority)

    # Clear input field after saving
    task_input.clear()

# Connect button to function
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

window.setLayout(layout)

# Show window
window.show()

# Run application
sys.exit(app.exec())