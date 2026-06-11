import sys
import os
from PyQt6.QtWidgets import (
    QApplication, QMainWindow, QTextEdit, QLabel,
    QFileDialog, QMessageBox, QToolBar,
)
from PyQt6.QtGui import QAction, QKeySequence
from PyQt6.QtCore import Qt


class TextEditorWindow(QMainWindow):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("ЛБ №4 — Завдання 3: Текстовий редактор")
        self.setMinimumSize(700, 500)
        self._current_file = None
        self._build_ui()
        self._build_menu()
        self._build_toolbar()
        self._build_statusbar()

    def _build_ui(self):
        self.editor = QTextEdit()
        self.editor.setPlaceholderText("Починайте вводити текст тут...")
        self.editor.textChanged.connect(self._on_text_changed)
        self.setCentralWidget(self.editor)

    def _build_menu(self):
        menubar = self.menuBar()

        file_menu = menubar.addMenu("Файл")

        self.act_new = QAction("Новий", self)
        self.act_new.setShortcut(QKeySequence("Ctrl+N"))
        self.act_new.setStatusTip("Створити новий документ")
        self.act_new.triggered.connect(self._new_file)
        file_menu.addAction(self.act_new)

        self.act_open = QAction("Відкрити…", self)
        self.act_open.setShortcut(QKeySequence("Ctrl+O"))
        self.act_open.setStatusTip("Відкрити файл з диску")
        self.act_open.triggered.connect(self._open_file)
        file_menu.addAction(self.act_open)

        self.act_save = QAction("Зберегти", self)
        self.act_save.setShortcut(QKeySequence("Ctrl+S"))
        self.act_save.setStatusTip("Зберегти поточний документ")
        self.act_save.triggered.connect(self._save_file)
        file_menu.addAction(self.act_save)

        self.act_save_as = QAction("Зберегти як…", self)
        self.act_save_as.setShortcut(QKeySequence("Ctrl+Shift+S"))
        self.act_save_as.triggered.connect(self._save_file_as)
        file_menu.addAction(self.act_save_as)

        file_menu.addSeparator()

        act_exit = QAction("Вийти", self)
        act_exit.setShortcut(QKeySequence("Ctrl+Q"))
        act_exit.triggered.connect(self.close)
        file_menu.addAction(act_exit)

        edit_menu = menubar.addMenu("Редагування")

        act_cut = QAction("Вирізати", self)
        act_cut.setShortcut(QKeySequence("Ctrl+X"))
        act_cut.triggered.connect(self.editor.cut)
        edit_menu.addAction(act_cut)

        act_copy = QAction("Копіювати", self)
        act_copy.setShortcut(QKeySequence("Ctrl+C"))
        act_copy.triggered.connect(self.editor.copy)
        edit_menu.addAction(act_copy)

        act_paste = QAction("Вставити", self)
        act_paste.setShortcut(QKeySequence("Ctrl+V"))
        act_paste.triggered.connect(self.editor.paste)
        edit_menu.addAction(act_paste)

        edit_menu.addSeparator()

        act_select_all = QAction("Виділити все", self)
        act_select_all.setShortcut(QKeySequence("Ctrl+A"))
        act_select_all.triggered.connect(self.editor.selectAll)
        edit_menu.addAction(act_select_all)

        help_menu = menubar.addMenu("Довідка")

        act_about = QAction("Про програму", self)
        act_about.setShortcut(QKeySequence("F1"))
        act_about.triggered.connect(self._show_about)
        help_menu.addAction(act_about)

        act_shortcuts = QAction("Гарячі клавіші", self)
        act_shortcuts.triggered.connect(self._show_shortcuts)
        help_menu.addAction(act_shortcuts)

    def _build_toolbar(self):
        toolbar = QToolBar("Основна панель")
        toolbar.setMovable(False)
        self.addToolBar(toolbar)
        toolbar.addAction(self.act_new)
        toolbar.addAction(self.act_open)
        toolbar.addAction(self.act_save)
        toolbar.addSeparator()

        act_clear = QAction("Очистити", self)
        act_clear.setStatusTip("Очистити весь текст")
        act_clear.triggered.connect(self._clear_editor)
        toolbar.addAction(act_clear)

    def _build_statusbar(self):
        self.status_file_label = QLabel("Новий документ")
        self.status_chars_label = QLabel("Символів: 0")
        self.statusBar().addWidget(self.status_file_label, 1)
        self.statusBar().addPermanentWidget(self.status_chars_label)
        self.statusBar().showMessage("Готово", 3000)

    def _on_text_changed(self):
        self.status_chars_label.setText(f"Символів: {len(self.editor.toPlainText())}")

    def _new_file(self):
        if self.editor.toPlainText():
            reply = QMessageBox.question(
                self, "Новий файл",
                "Зберегти поточний документ перед створенням нового?",
                QMessageBox.StandardButton.Yes |
                QMessageBox.StandardButton.No |
                QMessageBox.StandardButton.Cancel,
                )
            if reply == QMessageBox.StandardButton.Yes:
                self._save_file()
            elif reply == QMessageBox.StandardButton.Cancel:
                return
        self.editor.clear()
        self._current_file = None
        self.status_file_label.setText("Новий документ")
        self.setWindowTitle("ЛБ №4 — Завдання 3: Текстовий редактор")
        self.statusBar().showMessage("Новий документ створено", 3000)

    def _open_file(self):
        path, _ = QFileDialog.getOpenFileName(
            self, "Відкрити файл", "",
            "Текстові файли (*.txt);;Всі файли (*)"
        )
        if path:
            try:
                with open(path, encoding="utf-8") as f:
                    self.editor.setPlainText(f.read())
                self._current_file = path
                filename = os.path.basename(path)
                self.status_file_label.setText(filename)
                self.setWindowTitle(f"{filename} — Текстовий редактор")
                self.statusBar().showMessage(f"Відкрито: {filename}", 4000)
            except OSError as e:
                QMessageBox.critical(self, "Помилка", f"Не вдалося відкрити файл:\n{e}")

    def _save_file(self):
        if self._current_file:
            self._write_file(self._current_file)
        else:
            self._save_file_as()

    def _save_file_as(self):
        path, _ = QFileDialog.getSaveFileName(
            self, "Зберегти файл", "",
            "Текстові файли (*.txt);;Всі файли (*)"
        )
        if path:
            self._write_file(path)
            self._current_file = path

    def _write_file(self, path: str):
        try:
            with open(path, "w", encoding="utf-8") as f:
                f.write(self.editor.toPlainText())
            filename = os.path.basename(path)
            self.status_file_label.setText(filename)
            self.setWindowTitle(f"{filename} — Текстовий редактор")
            self.statusBar().showMessage(f"Збережено: {filename}", 4000)
        except OSError as e:
            QMessageBox.critical(self, "Помилка", f"Не вдалося зберегти файл:\n{e}")

    def _clear_editor(self):
        self.editor.clear()
        self.statusBar().showMessage("Текст очищено", 3000)

    def _show_about(self):
        QMessageBox.about(
            self, "Про програму",
            "<b>Текстовий редактор</b><br>"
            "Лабораторна робота №4, Завдання 3<br><br>"
            "Демонструє QMainWindow, меню, toolbar, statusBar<br>"
            "та стандартні діалоги PyQt6."
        )

    def _show_shortcuts(self):
        QMessageBox.information(
            self, "Гарячі клавіші",
            "Ctrl+N — Новий\n"
            "Ctrl+O — Відкрити\n"
            "Ctrl+S — Зберегти\n"
            "Ctrl+Shift+S — Зберегти як\n"
            "Ctrl+Q — Вийти\n"
            "F1 — Про програму"
        )


if __name__ == "__main__":
    app = QApplication(sys.argv)
    window = TextEditorWindow()
    window.show()
    sys.exit(app.exec())