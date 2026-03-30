import sys
from PyQt5.QtWidgets import QApplication, QMainWindow, QMessageBox
from ui.tran import Ui_MainWindow
import requests

class MyApp(QMainWindow):
    def __init__(self):
        super().__init__()
        self.ui = Ui_MainWindow()
        self.ui.setupUi(self)

        # Connect nút
        self.ui.pushButton.clicked.connect(self.encrypt)
        self.ui.pushButton_2.clicked.connect(self.decrypt)

    # ===== ENCRYPT =====
    def encrypt(self):
        url = "http://127.0.0.1:5000/api/transposition/encrypt"

        payload = {
            "plain_text": self.ui.plainTextEdit.toPlainText(),
            "key": self.ui.plainTextEdit_2.toPlainText()
        }

        try:
            response = requests.post(url, json=payload)
            if response.status_code == 200:
                data = response.json()
                self.ui.plainTextEdit_3.setPlainText(data["encrypted_text"])
                QMessageBox.information(self, "Info", "Encrypt OK")
            else:
                QMessageBox.warning(self, "Error", "API Error")
        except Exception as e:
            QMessageBox.warning(self, "Error", str(e))

    # ===== DECRYPT =====
    def decrypt(self):
        url = "http://127.0.0.1:5000/api/transposition/decrypt"

        payload = {
            "cipher_text": self.ui.plainTextEdit_3.toPlainText(),
            "key": self.ui.plainTextEdit_4.toPlainText()
        }

        try:
            response = requests.post(url, json=payload)
            if response.status_code == 200:
                data = response.json()
                self.ui.plainTextEdit.setPlainText(data["decrypted_text"])
                QMessageBox.information(self, "Info", "Decrypt OK")
            else:
                QMessageBox.warning(self, "Error", "API Error")
        except Exception as e:
            QMessageBox.warning(self, "Error", str(e))


if __name__ == "__main__":
    app = QApplication(sys.argv)
    window = MyApp()
    window.show()
    sys.exit(app.exec_())