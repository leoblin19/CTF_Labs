import sys
from PyQt6.QtWidgets import QApplication, QWidget, QVBoxLayout, QLineEdit, QPushButton, QLabel
import html

class VulnerableApp(QWidget):
    def __init__(self):
        super().__init__()
        self.initUI()

    def initUI(self):
        self.layout = QVBoxLayout()

        self.label = QLabel("Введите ваше имя:")
        self.layout.addWidget(self.label)

        self.input = QLineEdit()
        self.layout.addWidget(self.input)

        self.button = QPushButton("Отобразить")
        self.button.clicked.connect(self.display_text)
        self.layout.addWidget(self.button)

        # Сюда будем выводить результат
        self.result = QLabel("")
        self.layout.addWidget(self.result)

        self.setLayout(self.layout)
        self.setWindowTitle('PyQt XSS Demo')

    def display_text(self):
        #safe_input = html.escape(self.input.text())
        #self.result.setText(f"Привет, {safe_input}!")
        # Уязвимая строка: берем текст напрямую из поля ввода
        user_input = self.input.text()
        # Отрисовываем его как HTML в QLabel
        self.result.setText(f"Привет, {user_input}!")

if __name__ == '__main__':
    app = QApplication(sys.argv)
    ex = VulnerableApp()
    ex.show()
    sys.exit(app.exec())
