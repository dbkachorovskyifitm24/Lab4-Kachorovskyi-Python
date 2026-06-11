import sys
from PyQt6.QtWidgets import (
    QApplication, QWidget, QLabel, QPushButton, QLineEdit,
    QComboBox, QCheckBox, QSlider, QSpinBox,
    QVBoxLayout, QHBoxLayout, QFormLayout, QGroupBox, QMessageBox,
)
from PyQt6.QtCore import Qt


def validate_form(name: str, email: str, age: int) -> list[str]:
    errors = []
    if not name.strip():
        errors.append("Ім'я не може бути порожнім")
    if "@" not in email or "." not in email.split("@")[-1]:
        errors.append("Некоректний формат email")
    if age < 16 or age > 99:
        errors.append("Вік має бути від 16 до 99 років")
    return errors


class InteractiveForm(QWidget):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("ЛБ №4 — Завдання 2: Інтерактивна форма")
        self.setMinimumSize(460, 500)
        self._build_ui()
        self._connect_signals()

    def _build_ui(self):
        root = QVBoxLayout(self)
        root.setSpacing(10)
        root.setContentsMargins(16, 16, 16, 16)

        form_group = QGroupBox("Дані користувача")
        form = QFormLayout(form_group)

        self.name_edit = QLineEdit()
        self.name_edit.setPlaceholderText("Ім'я та прізвище")
        form.addRow("Ім'я*:", self.name_edit)

        self.email_edit = QLineEdit()
        self.email_edit.setPlaceholderText("email@example.com")
        form.addRow("Email*:", self.email_edit)

        self.age_spin = QSpinBox()
        self.age_spin.setRange(1, 120)
        self.age_spin.setValue(18)
        form.addRow("Вік*:", self.age_spin)

        self.city_combo = QComboBox()
        self.city_combo.addItems(["Київ", "Харків", "Одеса", "Дніпро", "Львів"])
        form.addRow("Місто:", self.city_combo)

        root.addWidget(form_group)

        slider_group = QGroupBox("Рівень підготовки")
        slider_layout = QHBoxLayout(slider_group)

        self.level_slider = QSlider(Qt.Orientation.Horizontal)
        self.level_slider.setRange(1, 5)
        self.level_slider.setValue(3)

        self.level_label = QLabel("Середній (3/5)")
        self.level_label.setFixedWidth(130)

        slider_layout.addWidget(self.level_slider)
        slider_layout.addWidget(self.level_label)
        root.addWidget(slider_group)

        notif_group = QGroupBox("Налаштування")
        notif_layout = QHBoxLayout(notif_group)

        self.notif_check = QCheckBox("Увімкнути сповіщення")
        self.notif_check.setChecked(True)

        notif_layout.addWidget(self.notif_check)
        notif_layout.addStretch()
        notif_layout.addWidget(QLabel("Місто доставки:"))
        notif_layout.addWidget(self.city_combo)
        root.addWidget(notif_group)

        preview_group = QGroupBox("Попередній перегляд")
        preview_layout = QVBoxLayout(preview_group)
        self.preview_label = QLabel("Заповніть форму вище...")
        self.preview_label.setWordWrap(True)
        preview_layout.addWidget(self.preview_label)
        root.addWidget(preview_group)

        btn_row = QHBoxLayout()
        self.reset_btn = QPushButton("Скинути")
        self.submit_btn = QPushButton("Підтвердити")
        self.submit_btn.setDefault(True)
        btn_row.addStretch()
        btn_row.addWidget(self.reset_btn)
        btn_row.addWidget(self.submit_btn)
        root.addLayout(btn_row)

        self.result_label = QLabel("")
        self.result_label.setAlignment(Qt.AlignmentFlag.AlignHCenter)
        root.addWidget(self.result_label)

    def _connect_signals(self):
        self.name_edit.textChanged.connect(self._update_preview)
        self.email_edit.textChanged.connect(self._update_preview)

        LEVELS = {1: "Початківець", 2: "Базовий", 3: "Середній",
                  4: "Просунутий", 5: "Експерт"}
        self.level_slider.valueChanged.connect(
            lambda v: self.level_label.setText(f"{LEVELS[v]} ({v}/5)")
        )

        self.notif_check.stateChanged.connect(
            lambda state: self.city_combo.setEnabled(
                state == Qt.CheckState.Checked.value
            )
        )

        self.age_spin.valueChanged.connect(self._update_preview)
        self.reset_btn.clicked.connect(self._reset)
        self.submit_btn.clicked.connect(self._submit)

    def _update_preview(self):
        name = self.name_edit.text().strip() or "—"
        email = self.email_edit.text().strip() or "—"
        age = self.age_spin.value()
        city = self.city_combo.currentText() if self.notif_check.isChecked() else "без міста"
        self.preview_label.setText(
            f"Ім'я: {name} | Email: {email} | Вік: {age} | Місто: {city}"
        )

    def _reset(self):
        self.name_edit.clear()
        self.email_edit.clear()
        self.age_spin.setValue(18)
        self.city_combo.setCurrentIndex(0)
        self.level_slider.setValue(3)
        self.notif_check.setChecked(True)
        self.result_label.setText("")
        self.preview_label.setText("Заповніть форму вище...")

    def _submit(self):
        errors = validate_form(
            self.name_edit.text(),
            self.email_edit.text(),
            self.age_spin.value(),
        )
        if errors:
            self.result_label.setText("⚠ " + " | ".join(errors))
            self.result_label.setStyleSheet("color: red;")
        else:
            self.result_label.setText("✔ Дані прийнято успішно!")
            self.result_label.setStyleSheet("color: green;")
            QMessageBox.information(
                self, "Успіх",
                f"Дані збережено!\n\n{self.preview_label.text()}"
            )


if __name__ == "__main__":
    app = QApplication(sys.argv)
    window = InteractiveForm()
    window.show()
    sys.exit(app.exec())