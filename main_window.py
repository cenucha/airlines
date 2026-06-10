import sys

from PyQt6 import QtGui
from PyQt6.QtWidgets import QDialog, QTableWidgetItem, QApplication
from table import Ui_Table
from login import Ui_Login
from database import * # добавили close_connection
connector = create_connection()


class Main(QDialog, Ui_Table):
    def __init__(self, user_data):
        super().__init__()
        self.setupUi(self)

        self.label.setText(f"Рейсы пассажира: {user_data[1]} {user_data[2]}")

        self.load_table(user_data)

    def load_table(self, user_data):
        self.tableWidget.setRowCount(0)

        cursor = connector.cursor()
        cursor.execute("""SELECT passport_passenger, id_ticket, price_ticket, id_voyage, date_start, DATE_ADD(date_start, INTERVAL time_fly HOUR) AS end_datetime, voyage.status
        FROM passenger
        JOIN ticket ON ticket.passenger = passenger.passport_passenger
        JOIN voyage ON ticket.voyage = voyage.id_voyage
        JOIN path ON path.id_path = voyage.path
        WHERE passenger.passport_passenger = %s;""", (user_data[0],))

        flights = cursor.fetchall()

        for flight in flights:
            row_position = self.tableWidget.rowCount()
            self.tableWidget.insertRow(row_position)

            for column_index in range(len(flight)):
                self.tableWidget.setItem(row_position, column_index, QTableWidgetItem(str(flight[column_index])))

            # ПРОВЕРКА СТАТУСА (индекс 6 - это voyage.status)
            status = flight[6]  # или flight[-1], если статус всегда последний
            if status.lower() == "отменен" or status.lower() == "отменён":
                for column_index in range(len(flight)):
                    item = self.tableWidget.item(row_position, column_index)
                    if item:
                        item.setBackground(QtGui.QColor(176,0,0))  # Светло-красный
                        # Или можно использовать другой цвет:
                        # item.setBackground(QtGui.QColor(255, 100, 100))  # Ярко-красный


if __name__ == "__main__":
    app = QApplication(sys.argv)
    window = Main()
    window.show()
    sys.exit(app.exec())