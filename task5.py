import sys
from PyQt6.QtWidgets import (
    QApplication, QMainWindow, QWidget, QLabel, QPushButton,
    QLineEdit, QListWidget, QDialog, QDialogButtonBox,
    QVBoxLayout, QHBoxLayout, QFormLayout, QGroupBox,
    QMessageBox, QInputDialog, QComboBox, QSpinBox,
)
from PyQt6.QtCore import Qt


GLOBAL_QSS = """
QWidget {
    background-color: #F5F7FA;
    font-family: "Segoe UI", Arial, sans-serif;
    font-size: 13px;
    color: #2C3E50;
}
QLabel {
    color: #2C3E50;
    font-size: 13px;
}
QLabel#title_label {
    font-size: 16px;
    font-weight: bold;
    color: #1A5276;
}
QPushButton {
    background-color: #2E86C1;
    color: white;
    border: none;
    border-radius: 6px;
    padding: 8px 20px;
    font-weight: bold;
}
QPushButton:hover {
    background-color: #1A5276;
}
QPushButton:pressed {
    background-color: #154360;
}
QPushButton:disabled {
    background-color: #AEB6BF;
    color: #7F8C8D;
}
QPushButton#danger_btn {
    background-color: #C0392B;
}
QPushButton#danger_btn:hover {
    background-color: #922B21;
}
QLineEdit, QSpinBox, QComboBox {
    background-color: white;
    border: 1px solid #AEB6BF;
    border-radius: 4px;
    padding: 5px 8px;
}
QLineEdit:focus, QSpinBox:focus, QComboBox:focus {
    border: 2px solid #2E86C1;
}
QListWidget {
    background-color: white;
    border: 1px solid #AEB6BF;
    border-radius: 4px;
    padding: 4px;
}
QListWidget::item:selected {
    background-color: #2E86C1;
    color: white;
    border-radius: 3px;
}
QListWidget::item:hover {
    background-color: #D6EAF8;
}
QGroupBox {
    border: 1px solid #D5D8DC;
    border-radius: 6px;
    margin-top: 10px;
    padding-top: 10px;
    font-weight: bold;
}
QGroupBox::title {
    subcontrol-origin: margin;
    left: 10px;
    color: #1A5276;
}
"""


class AddStudentDialog(QDialog):
    def __init__(self, parent=None):
        super().__init__(parent)
        self.setWindowTitle("Додати студента")
        self.setMinimumWidth(340)
        self.setModal(True)
        self._build_ui()

    def _build_ui(self):
        layout = QVBoxLayout(self)
        form = QFormLayout()

        self.name_edit = QLineEdit()
        self.name_edit.setPlaceholderText("Ім'я та прізвище")
        form.addRow("Ім'я*:", self.name_edit)

        self.group_combo = QComboBox()
        self.group_combo.addItems(["КІб-1-24", "КІб-2-24", "КІб-1-23", "КІб-2-23"])
        form.addRow("Група:", self.group_combo)

        self.score_spin = QSpinBox()
        self.score_spin.setRange(0, 100)
        self.score_spin.setValue(75)
        form.addRow("Бал:", self.score_spin)

        layout.addLayout(form)

        self.error_label = QLabel("")
        self.error_label.setStyleSheet("color: red;")
        layout.addWidget(self.error_label)

        buttons = QDialogButtonBox(
            QDialogButtonBox.StandardButton.Ok |
            QDialogButtonBox.StandardButton.Cancel
        )
        buttons.accepted.connect(self._on_accept)
        buttons.rejected.connect(self.reject)
        layout.addWidget(buttons)

    def _on_accept(self):
        if not self.name_edit.text().strip():
            self.error_label.setText("⚠ Ім'я не може бути порожнім")
            return
        self.accept()

    def get_data(self) -> dict:
        return {
            "name": self.name_edit.text().strip(),
            "group": self.group_combo.currentText(),
            "score": self.score_spin.value(),
        }


class StyledMainWindow(QMainWindow):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("ЛБ №4 — Завдання 5: Діалоги та QSS")
        self.setMinimumSize(560, 580)
        self._students = []
        self._build_ui()

    def _build_ui(self):
        central = QWidget()
        self.setCentralWidget(central)
        root = QVBoxLayout(central)
        root.setSpacing(12)
        root.setContentsMargins(16, 16, 16, 16)

        title = QLabel("Журнал успішності")
        title.setObjectName("title_label")
        title.setAlignment(Qt.AlignmentFlag.AlignHCenter)
        root.addWidget(title)

        list_group = QGroupBox("Список студентів")
        list_layout = QVBoxLayout(list_group)
        self.student_list = QListWidget()
        list_layout.addWidget(self.student_list)
        root.addWidget(list_group)

        dialog_group = QGroupBox("Діалогові вікна")
        btn_layout = QVBoxLayout(dialog_group)

        btn1 = QPushButton("1. Додати студента (власний QDialog)")
        btn1.clicked.connect(self._open_add_dialog)
        btn_layout.addWidget(btn1)

        btn2 = QPushButton("2. Ввести примітку (QInputDialog)")
        btn2.clicked.connect(self._open_input_dialog)
        btn_layout.addWidget(btn2)

        self.delete_btn = QPushButton("3. Видалити обраного (QMessageBox)")
        self.delete_btn.setObjectName("danger_btn")
        self.delete_btn.clicked.connect(self._open_confirm_dialog)
        btn_layout.addWidget(self.delete_btn)

        root.addWidget(dialog_group)

        status_group = QGroupBox("Статус")
        status_layout = QVBoxLayout(status_group)
        self.status_label = QLabel("Список порожній. Додайте студентів.")
        self.status_label.setWordWrap(True)
        status_layout.addWidget(self.status_label)
        root.addWidget(status_group)

    def _open_add_dialog(self):
        dlg = AddStudentDialog(self)
        if dlg.exec() == QDialog.DialogCode.Accepted:
            data = dlg.get_data()
            self._students.append(data)
            self.student_list.addItem(
                f"{data['name']}  ({data['group']})  —  {data['score']} балів"
            )
            self.status_label.setText(
                f"✔ Додано: {data['name']} | {data['group']} | {data['score']} балів"
            )

    def _open_input_dialog(self):
        text, ok = QInputDialog.getText(
            self, "Примітка", "Введіть загальну примітку до журналу:"
        )
        if ok and text.strip():
            self.status_label.setText(f"📝 Примітка: {text.strip()}")

    def _open_confirm_dialog(self):
        selected = self.student_list.currentRow()
        if selected < 0:
            QMessageBox.warning(self, "Увага", "Спочатку оберіть студента зі списку.")
            return
        name = self._students[selected]["name"]
        reply = QMessageBox.question(
            self, "Підтвердження видалення",
            f"Дійсно видалити студента «{name}»?",
            QMessageBox.StandardButton.Yes | QMessageBox.StandardButton.No,
            )
        if reply == QMessageBox.StandardButton.Yes:
            self._students.pop(selected)
            self.student_list.takeItem(selected)
            self.status_label.setText(f"🗑 Видалено: {name}")


if __name__ == "__main__":
    app = QApplication(sys.argv)
    app.setStyleSheet(GLOBAL_QSS)
    window = StyledMainWindow()
    window.show()
    sys.exit(app.exec())