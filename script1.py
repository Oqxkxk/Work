import sys
from PyQt5.QtWidgets import QApplication, QLabel

app = QApplication(sys.argv)

label = QLabel("Привет!")
label.show()

sys.exit(app.exec_())