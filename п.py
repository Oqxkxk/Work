import sys
import requests

from PyQt5.QtWidgets import *
from PyQt5.QtGui import QFont
from PyQt5.QtCore import Qt


class CountryApp(QWidget):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Інформаційний центр світу")
        self.setGeometry(300, 200, 400, 350)
        self.input = QLineEdit()
        self.input.setPlaceholderText("Введіть країну")
        self.button = QPushButton("Пошук")
        self.button.clicked.connect(self.search)
        self.result = QLabel("Результат")
        self.result.setFont(QFont("Arial", 12))
        self.result.setAlignment(Qt.AlignCenter)
        layout = QVBoxLayout()
        layout.addWidget(self.input)
        layout.addWidget(self.button)
        layout.addWidget(self.result)
        self.setLayout(layout)

    def search(self):
        country = self.input.text().lower()
        url = "https://raw.githubusercontent.com/mledoze/countries/master/dist/countries.json"
        response = requests.get(url)
        data = response.json()
        for item in data:
            name = item["name"]["common"].lower()
            if name == country:
                capital = item.get("capital", ["Немає"])[0]
                region = item.get("region", "Немає")
                flag = item.get("flag", "🏳")
                self.result.setText(
                    f"Країна: {item['name']['common']}\n\n"
                    f"Столиця: {capital}\n"
                    f"Регіон: {region}\n\n"
                    f"Прапор: {flag}"
                )
                return
        self.result.setText("Країну не знайдено")


app = QApplication(sys.argv)
window = CountryApp()
window.show()
sys.exit(app.exec_())
