import sys
from PyQt6.QtWidgets import (
    QApplication, QWidget, QLabel,
    QLineEdit, QDateEdit, QComboBox,
    QPushButton, QVBoxLayout
)
from PyQt6.QtCore import QDate


app = QApplication(sys.argv)

window = QWidget()
window.setWindowTitle("To-Do App")
window.resize(400, 300)

# Widgets
task_label = QLabel("Task:")
task_input = QLineEdit()

deadline_label = QLabel("Deadline:")
deadline_input = QDateEdit()
deadline_input.setDate(QDate.currentDate())

priority_label = QLabel("Priority:")
priority_input = QComboBox()
priority_input.addItems(["Low", "Medium", "High"])

add_button = QPushButton("Add Task")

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

window.show()

sys.exit(app.exec())