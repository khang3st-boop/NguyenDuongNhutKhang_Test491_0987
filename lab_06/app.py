import sys
from PyQt5.QtWidgets import QApplication, QMainWindow, QMessageBox
from ui.ecc import Ui_MainWindow   # file .ui bạn đã convert

class TranspositionCipher(QMainWindow):
    def __init__(self):
        super().__init__()
        self.ui = Ui_MainWindow()
        self.ui.setupUi(self)

        # Gắn sự kiện nút
        self.ui.pushButton.clicked.connect(self.encrypt)
        self.ui.pushButton_2.clicked.connect(self.decrypt)

    # ================= ENCRYPT =================
    def encrypt(self):
        text = self.ui.plainTextEdit.toPlainText()
        key = self.ui.plainTextEdit_2.toPlainText()

        if not text or not key:
            QMessageBox.warning(self, "Error", "Please enter text and key")
            return

        try:
            key = int(key)
            result = self.encrypt_transposition(text, key)
            self.ui.plainTextEdit_3.setPlainText(result)
        except:
            QMessageBox.warning(self, "Error", "Key must be a number")

    def encrypt_transposition(self, text, key):
        cipher = [''] * key

        for col in range(key):
            pointer = col
            while pointer < len(text):
                cipher[col] += text[pointer]
                pointer += key

        return ''.join(cipher)

    # ================= DECRYPT =================
    def decrypt(self):
        text = self.ui.plainTextEdit_3.toPlainText()
        key = self.ui.plainTextEdit_4.toPlainText()

        if not text or not key:
            QMessageBox.warning(self, "Error", "Please enter cipher and key")
            return

        try:
            key = int(key)
            result = self.decrypt_transposition(text, key)
            self.ui.plainTextEdit.setPlainText(result)
        except:
            QMessageBox.warning(self, "Error", "Key must be a number")

    def decrypt_transposition(self, cipher, key):
        num_cols = key
        num_rows = len(cipher) // key + (len(cipher) % key != 0)
        num_shaded_boxes = (num_cols * num_rows) - len(cipher)

        plaintext = [''] * num_rows
        col = 0
        row = 0

        for symbol in cipher:
            plaintext[row] += symbol
            row += 1

            if (row == num_rows) or (row == num_rows - 1 and col >= num_cols - num_shaded_boxes):
                row = 0
                col += 1

        return ''.join(plaintext)


# ================= RUN APP =================
if __name__ == "__main__":
    app = QApplication(sys.argv)
    window = TranspositionCipher()
    window.show()
    sys.exit(app.exec_())