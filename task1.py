import sys
from PyQt6.QtWidgets import (
    QApplication, QWidget, QLabel, QPushButton, QLineEdit,
    QComboBox, QCheckBox, QSlider, QSpinBox, QProgressBar,
    QVBoxLayout, QHBoxLayout, QFormLayout, QGroupBox,
)
from PyQt6.QtCore import Qt


class MainWidget(QWidget):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("ЛБ №4 — Завдання 1: Базові віджети")
        self.setMinimumSize(480, 520)
        self._build_ui()

    def _build_ui(self):
        root = QVBoxLayout(self)
        root.setSpacing(12)
        root.setContentsMargins(16, 16, 16, 16)

        title = QLabel("Реєстрація користувача")
        title.setAlignment(Qt.AlignmentFlag.AlignHCenter)
        font = title.font()
        font.setPointSize(14)
        font.setBold(True)
        title.setFont(font)
        root.addWidget(title)

        form_group = QGroupBox("Особисті дані")
        form_layout = QFormLayout(form_group)
        form_layout.setSpacing(8)

        self.name_edit = QLineEdit()
        self.name_edit.setPlaceholderText("Введіть ім'я та прізвище")
        self.name_edit.setToolTip("Повне ім'я латиницею або кирилицею")
        form_layout.addRow("Ім'я:", self.name_edit)

        self.email_edit = QLineEdit()
        self.email_edit.setPlaceholderText("example@domain.com")
        self.email_edit.setToolTip("Дійсна адреса електронної пошти")
        form_layout.addRow("Email:", self.email_edit)

        self.role_combo = QComboBox()
        self.role_combo.addItems(["Студент", "Викладач", "Адміністратор"])
        self.role_combo.setToolTip("Оберіть роль у системі")
        form_layout.addRow("Роль:", self.role_combo)

        self.age_spin = QSpinBox()
        self.age_spin.setRange(16, 100)
        self.age_spin.setValue(18)
        self.age_spin.setToolTip("Вік від 16 до 100 років")
        form_layout.addRow("Вік:", self.age_spin)

        root.addWidget(form_group)

        slider_group = QGroupBox("Рівень знань Python (0–100)")
        slider_v = QVBoxLayout(slider_group)

        slider_row = QHBoxLayout()
        self.skill_label = QLabel("50")
        self.skill_label.setFixedWidth(30)
        self.skill_label.setAlignment(Qt.AlignmentFlag.AlignRight | Qt.AlignmentFlag.AlignVCenter)

        self.skill_slider = QSlider(Qt.Orientation.Horizontal)
        self.skill_slider.setRange(0, 100)
        self.skill_slider.setValue(50)
        self.skill_slider.setToolTip("Пересуньте для оцінки рівня")

        slider_row.addWidget(self.skill_label)
        slider_row.addWidget(self.skill_slider)
        slider_v.addLayout(slider_row)

        self.skill_progress = QProgressBar()
        self.skill_progress.setRange(0, 100)
        self.skill_progress.setValue(50)
        slider_v.addWidget(self.skill_progress)

        self.skill_slider.valueChanged.connect(
            lambda v: (self.skill_label.setText(str(v)), self.skill_progress.setValue(v))
        )
        root.addWidget(slider_group)

        check_group = QGroupBox("Погодження")
        check_row = QHBoxLayout(check_group)

        self.terms_check = QCheckBox("Погоджуюсь з умовами")
        self.terms_check.setToolTip("Обов'язкове поле")
        self.newsletter_check = QCheckBox("Отримувати розсилку")
        self.newsletter_check.setChecked(True)

        check_row.addWidget(self.terms_check)
        check_row.addWidget(self.newsletter_check)
        root.addWidget(check_group)

        btn_row = QHBoxLayout()
        self.submit_btn = QPushButton("Зареєструватись")
        self.submit_btn.setEnabled(False)
        self.submit_btn.setToolTip("Заповніть форму та прийміть умови")

        clear_btn = QPushButton("Очистити")
        clear_btn.setToolTip("Скинути всі поля до початкових значень")

        btn_row.addStretch()
        btn_row.addWidget(clear_btn)
        btn_row.addWidget(self.submit_btn)
        root.addLayout(btn_row)

        self.terms_check.stateChanged.connect(
            lambda state: self.submit_btn.setEnabled(
                state == Qt.CheckState.Checked.value
            )
        )
        clear_btn.clicked.connect(self._reset_form)

        self.status_label = QLabel("")
        self.status_label.setAlignment(Qt.AlignmentFlag.AlignHCenter)
        root.addWidget(self.status_label)

        self.submit_btn.clicked.connect(self._on_submit)

    def _reset_form(self):
        self.name_edit.clear()
        self.email_edit.clear()
        self.role_combo.setCurrentIndex(0)
        self.age_spin.setValue(18)
        self.skill_slider.setValue(50)
        self.terms_check.setChecked(False)
        self.newsletter_check.setChecked(True)
        self.status_label.setText("")

    def _on_submit(self):
        name = self.name_edit.text().strip()
        email = self.email_edit.text().strip()
        if not name or not email:
            self.status_label.setText("⚠ Заповніть ім'я та email")
            return
        self.status_label.setText(
            f"✔ Зареєстровано: {name} | {self.role_combo.currentText()}"
        )


if __name__ == "__main__":
    app = QApplication(sys.argv)
    window = MainWidget()
    window.show()
    sys.exit(app.exec())