import sys
from PyQt6.QtWidgets import (
    QApplication, QWidget, QLabel, QPushButton, QLineEdit,
    QSlider, QListWidget, QListWidgetItem, QVBoxLayout,
    QHBoxLayout, QGroupBox, QCheckBox, QSplitter,
)
from PyQt6.QtCore import Qt, pyqtSignal


class FilterPanel(QWidget):
    filter_changed = pyqtSignal(str)
    min_score_changed = pyqtSignal(int)

    def __init__(self, parent=None):
        super().__init__(parent)
        self._build_ui()

    def _build_ui(self):
        layout = QVBoxLayout(self)
        layout.setContentsMargins(0, 0, 0, 0)

        group = QGroupBox("Панель фільтрів")
        inner = QVBoxLayout(group)

        self.search_edit = QLineEdit()
        self.search_edit.setPlaceholderText("Пошук за ім'ям...")
        self.search_edit.textChanged.connect(self.filter_changed.emit)
        inner.addWidget(QLabel("Пошук:"))
        inner.addWidget(self.search_edit)

        self.score_slider = QSlider(Qt.Orientation.Horizontal)
        self.score_slider.setRange(0, 100)
        self.score_slider.setValue(0)
        self.score_label = QLabel("Мін. бал: 0")
        self.score_slider.valueChanged.connect(self._on_score_changed)

        inner.addWidget(self.score_label)
        inner.addWidget(self.score_slider)

        self.live_check = QCheckBox("Живе оновлення")
        self.live_check.setChecked(True)
        inner.addWidget(self.live_check)

        reset_btn = QPushButton("Скинути фільтри")
        reset_btn.clicked.connect(self._reset)
        inner.addWidget(reset_btn)

        inner.addStretch()
        layout.addWidget(group)

    def _on_score_changed(self, value: int):
        self.score_label.setText(f"Мін. бал: {value}")
        if self.live_check.isChecked():
            self.min_score_changed.emit(value)

    def _reset(self):
        self.search_edit.blockSignals(True)
        self.score_slider.blockSignals(True)
        self.search_edit.clear()
        self.score_slider.setValue(0)
        self.score_label.setText("Мін. бал: 0")
        self.search_edit.blockSignals(False)
        self.score_slider.blockSignals(False)
        self.filter_changed.emit("")
        self.min_score_changed.emit(0)


class ResultPanel(QWidget):
    item_selected = pyqtSignal(str, int)

    _ALL_STUDENTS = [
        ("Олена Коваль", 95), ("Іван Мельник", 78), ("Марія Бойко", 92),
        ("Петро Гончар", 65), ("Анна Шевченко", 88), ("Дмитро Павленко", 55),
        ("Олег Кравченко", 71), ("Тетяна Лисенко", 84), ("Василь Сидоренко", 60),
        ("Надія Романенко", 97),
    ]

    def __init__(self, parent=None):
        super().__init__(parent)
        self._current_filter = ""
        self._min_score = 0
        self._build_ui()
        self._refresh_list()

    def _build_ui(self):
        layout = QVBoxLayout(self)
        layout.setContentsMargins(0, 0, 0, 0)

        group = QGroupBox("Результати")
        inner = QVBoxLayout(group)

        self.count_label = QLabel("Знайдено: 10")
        inner.addWidget(self.count_label)

        self.list_widget = QListWidget()
        self.list_widget.itemClicked.connect(self._on_item_clicked)
        inner.addWidget(self.list_widget)

        layout.addWidget(group)

    def apply_filter(self, text: str):
        self._current_filter = text.lower()
        self._refresh_list()

    def apply_min_score(self, score: int):
        self._min_score = score
        self._refresh_list()

    def _refresh_list(self):
        self.list_widget.clear()
        filtered = [
            (name, score) for name, score in self._ALL_STUDENTS
            if self._current_filter in name.lower() and score >= self._min_score
        ]
        for name, score in filtered:
            item = QListWidgetItem(f"{name}  —  {score} балів")
            item.setData(Qt.ItemDataRole.UserRole, (name, score))
            self.list_widget.addItem(item)
        self.count_label.setText(f"Знайдено: {len(filtered)}")

    def _on_item_clicked(self, item: QListWidgetItem):
        name, score = item.data(Qt.ItemDataRole.UserRole)
        self.item_selected.emit(name, score)


class StudentBoardWidget(QWidget):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("ЛБ №4 — Завдання 4: Кастомні сигнали")
        self.setMinimumSize(700, 480)
        self._build_ui()
        self._connect_components()

    def _build_ui(self):
        root = QVBoxLayout(self)

        splitter = QSplitter(Qt.Orientation.Horizontal)
        self.filter_panel = FilterPanel()
        self.result_panel = ResultPanel()
        splitter.addWidget(self.filter_panel)
        splitter.addWidget(self.result_panel)
        splitter.setSizes([220, 480])
        root.addWidget(splitter)

        detail_group = QGroupBox("Деталі обраного студента")
        detail_layout = QHBoxLayout(detail_group)
        self.detail_label = QLabel("Оберіть студента зі списку...")
        self.detail_label.setWordWrap(True)

        self.disconnect_btn = QPushButton("Відключити сигнал item_selected")
        self.disconnect_btn.setCheckable(True)
        self.disconnect_btn.clicked.connect(self._toggle_disconnect)

        detail_layout.addWidget(self.detail_label, 1)
        detail_layout.addWidget(self.disconnect_btn)
        root.addWidget(detail_group)

    def _connect_components(self):
        self.filter_panel.filter_changed.connect(self.result_panel.apply_filter)
        self.filter_panel.min_score_changed.connect(self.result_panel.apply_min_score)
        self.result_panel.item_selected.connect(self._on_student_selected)

    def _on_student_selected(self, name: str, score: int):
        grade = "Відмінно" if score >= 90 else "Добре" if score >= 75 else "Задовільно"
        self.detail_label.setText(f"<b>{name}</b> — {score} балів ({grade})")

    def _toggle_disconnect(self, checked: bool):
        if checked:
            self.result_panel.item_selected.disconnect(self._on_student_selected)
            self.disconnect_btn.setText("Підключити сигнал item_selected")
            self.detail_label.setText("⛔ Сигнал відключено — кліки не оброблюються")
        else:
            self.result_panel.item_selected.connect(self._on_student_selected)
            self.disconnect_btn.setText("Відключити сигнал item_selected")
            self.detail_label.setText("✔ Сигнал підключено знову")


if __name__ == "__main__":
    app = QApplication(sys.argv)
    window = StudentBoardWidget()
    window.show()
    sys.exit(app.exec())