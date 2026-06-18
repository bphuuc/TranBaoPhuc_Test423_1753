import sys
import requests
from PyQt5.QtWidgets import QApplication, QWidget, QVBoxLayout, QLabel, QTextEdit, QLineEdit, QPushButton, QMessageBox

class TranspositionUI(QWidget):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Transposition Cipher - Trần Bảo Phúc - 1753")
        self.resize(500, 450)
        
        # Tạo Layout chính
        layout = QVBoxLayout()
        
        # 1. Nhập Khóa (txt_key)
        self.lbl_key = QLabel("Nhập Khóa (Key - Số nguyên):")
        self.txt_key = QLineEdit()
        layout.addWidget(self.lbl_key)
        layout.addWidget(self.txt_key)
        
        # 2. Nhập Văn bản (txt_input)
        self.lbl_input = QLabel("Nhập văn bản:")
        self.txt_input = QTextEdit()
        layout.addWidget(self.lbl_input)
        layout.addWidget(self.txt_input)
        
        # 3. Nút Mã hóa (btn_encrypt)
        self.btn_encrypt = QPushButton("Mã Hóa (Encrypt)")
        self.btn_encrypt.setStyleSheet("background-color: #4CAF50; color: white; font-weight: bold;")
        self.btn_encrypt.clicked.connect(self.encrypt_action)
        layout.addWidget(self.btn_encrypt)
        
        # 4. Nút Giải mã (btn_decrypt)
        self.btn_decrypt = QPushButton("Giải Mã (Decrypt)")
        self.btn_decrypt.setStyleSheet("background-color: #2196F3; color: white; font-weight: bold;")
        self.btn_decrypt.clicked.connect(self.decrypt_action)
        layout.addWidget(self.btn_decrypt)
        
        # 5. Kết quả (txt_output)
        self.lbl_output = QLabel("Kết quả:")
        self.txt_output = QTextEdit()
        self.txt_output.setReadOnly(True)
        layout.addWidget(self.lbl_output)
        layout.addWidget(self.txt_output)
        
        self.setLayout(layout)

    # --- Các hàm xử lý API ---
    def encrypt_action(self):
        url = "http://127.0.0.1:5000/api/transposition/encrypt"
        payload = {"plain_text": self.txt_input.toPlainText(), "key": self.txt_key.text()}
        try:
            response = requests.post(url, json=payload)
            if response.status_code == 200:
                self.txt_output.setPlainText(response.json()['encrypted_text'])
        except:
            QMessageBox.critical(self, "Lỗi", "Không kết nối được API!")

    def decrypt_action(self):
        url = "http://127.0.0.1:5000/api/transposition/decrypt"
        payload = {"cipher_text": self.txt_input.toPlainText(), "key": self.txt_key.text()}
        try:
            response = requests.post(url, json=payload)
            if response.status_code == 200:
                self.txt_output.setPlainText(response.json()['decrypted_text'])
        except:
            QMessageBox.critical(self, "Lỗi", "Không kết nối được API!")

if __name__ == "__main__":
    app = QApplication(sys.argv)
    window = TranspositionUI()
    window.show()
    sys.exit(app.exec_())