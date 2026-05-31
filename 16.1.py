import sys
from PyQt5 import QtWidgets, QtCore
from currency_converter import CurrencyConverter


class Main(QtWidgets.QMainWindow):
    def __init__(self):
        QtWidgets.QMainWindow.__init__(self)
        self.prepare_gui()

    def prepare_gui(self):
        self.setWindowTitle("Конвертер валют")
        self.setFixedSize(520, 580)
        self.setStyleSheet("background-color: #22222e;")

        self.label_top = QtWidgets.QLabel("Конвертер валют", self)
        self.label_top.setGeometry(80, 30, 400, 60)
        self.label_top.setStyleSheet("color: white; font-size: 26px; font-weight: bold;")

        self.edit_money = QtWidgets.QLineEdit(self)
        self.edit_money.setGeometry(70, 130, 380, 55)
        self.edit_money.setPlaceholderText("Сумма")
        self.edit_money.setStyleSheet(self.line_style())

        self.edit_from = QtWidgets.QLineEdit(self)
        self.edit_from.setGeometry(70, 200, 380, 55)
        self.edit_from.setPlaceholderText("Из валюты (USD)")
        self.edit_from.setStyleSheet(self.line_style())

        self.edit_to = QtWidgets.QLineEdit(self)
        self.edit_to.setGeometry(70, 270, 380, 55)
        self.edit_to.setPlaceholderText("В валюту (RUB)")
        self.edit_to.setStyleSheet(self.line_style())

        self.edit_res = QtWidgets.QLineEdit(self)
        self.edit_res.setGeometry(70, 340, 380, 55)
        self.edit_res.setReadOnly(True)
        self.edit_res.setPlaceholderText("Результат")
        self.edit_res.setStyleSheet(self.line_style())

        self.button_convert = QtWidgets.QPushButton("Конвертировать", self)
        self.button_convert.setGeometry(70, 430, 380, 60)
        self.button_convert.setStyleSheet("""
            QPushButton {
                background-color: #fb5b5d;
                color: white;
                font-size: 18px;
                border-radius: 30px;
            }
            QPushButton:pressed {
                background-color: #fa4244;
            }
        """)
        self.button_convert.clicked.connect(self.do_convert)

    def line_style(self):
        return """
            QLineEdit {
                background-color: #2c2c3e;
                color: white;
                font-size: 16px;
                border: 2px solid #668867;
                border-radius: 30px;
                padding-left: 15px;
            }
        """

    def do_convert(self):
        cc = CurrencyConverter(fallback_on_wrong_date=True)
        a_text = self.edit_money.text()
        f_code = self.edit_from.text().upper().strip()
        t_code = self.edit_to.text().upper().strip()

        if not (a_text and f_code and t_code):
            self.show_error("Заполните все поля")
            return

        try:
            val = float(a_text)
            if val <= 0:
                self.show_error("Сумма должна быть > 0")
                return
            out = cc.convert(val, f_code, t_code)
            self.edit_res.setText(str(round(out, 2)))
        except:
            self.show_error("Ошибка конвертации")

    def show_error(self, msg):
        QtWidgets.QMessageBox.critical(self, "Ошибка", msg)


if __name__ == "__main__":
    app = QtWidgets.QApplication(sys.argv)
    w = Main()
    w.show()
    sys.exit(app.exec_())
