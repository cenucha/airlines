import sys
from PyQt6.QtWidgets import QDialog, QApplication, QMessageBox
from main_window import Main
from login import Ui_Login
from database import * # добавили close_connection
connector = create_connection()

class Login(QDialog, Ui_Login):
    def __init__(self):
        super().__init__()
        self.setupUi(self)

        self.pushButton.clicked.connect(self.check_user)

    def check_user(self):
        passport = self.lineEdit.text()
        print(f"Паспорт: {passport}")
        cursor = connector.cursor()
        cursor.execute("SELECT * FROM passenger WHERE passport_passenger = %s", (passport,))
        client = cursor.fetchone()
        print(client)
        cursor.close()

        if client:
            QMessageBox.information(self, 'Успешно', f'Добро пожаловать, {client[1]} {client[2]}!')
            self.main_window = Main(client)
            self.main_window.show()
            self.close()

        else:
            QMessageBox.warning(self, 'Ошибка', 'Пассажир с такими данными не найден')



if __name__ == "__main__":
    app = QApplication(sys.argv)
    window = Login()
    window.show()
    sys.exit(app.exec())