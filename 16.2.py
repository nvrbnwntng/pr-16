import sys
from PyQt5 import QtWidgets

class MyGameApp(QtWidgets.QMainWindow):
    def __init__(self):

        super().__init__()

        self.setWindowTitle("Мои любимые игры")
        self.setGeometry(500, 200, 600, 650)
        self.setStyleSheet("background-color: #2c2c3e;")

        self.create_labels()
        self.create_inputs()
        self.create_buttons()
        self.create_list()

    def create_labels(self):
        self.header = QtWidgets.QLabel("🎮 КАТАЛОГ ИГР 🎮", self)
        self.header.setGeometry(180, 20, 300, 60)
        self.header.setStyleSheet("color: #ffaa66; font-size: 24px; font-weight: bold;")

    def create_inputs(self):
        self.name_field = QtWidgets.QLineEdit(self)
        self.name_field.setGeometry(50, 100, 500, 45)
        self.name_field.setPlaceholderText("Введи название игры...")
        self.name_field.setStyleSheet("background-color: #3a3a4e; color: white; border-radius: 15px; padding: 10px;")

    
        self.genre_box = QtWidgets.QComboBox(self)
        self.genre_box.setGeometry(50, 165, 240, 40)
        # добавляем варианты жанров
        self.genre_box.addItem("RPG")
        self.genre_box.addItem("Экшен")
        self.genre_box.addItem("Стратегия")
        self.genre_box.addItem("Симулятор")
        self.genre_box.addItem("Приключение")
        self.genre_box.setStyleSheet("background-color: #3a3a4e; color: white; border-radius: 15px; padding: 5px;")

        self.status_box = QtWidgets.QComboBox(self)
        self.status_box.setGeometry(310, 165, 240, 40)
        self.status_box.addItem("✅ Прошел")
        self.status_box.addItem("🔄 Сейчас играю")
        self.status_box.addItem("⏸️ Хочу поиграть")
        self.status_box.setStyleSheet("background-color: #3a3a4e; color: white; border-radius: 15px; padding: 5px;")

    def create_buttons(self):
        self.add_button = QtWidgets.QPushButton("➕ Добавить игру", self)
        self.add_button.setGeometry(50, 500, 240, 50)
        self.add_button.setStyleSheet("background-color: #66aa66; color: white; font-size: 15px; border-radius: 25px;")
        # привязываем функцию к кнопке
        self.add_button.clicked.connect(self.add_new_game)

        self.del_button = QtWidgets.QPushButton("❌ Удалить игру", self)
        self.del_button.setGeometry(310, 500, 240, 50)
        self.del_button.setStyleSheet("background-color: #cc6666; color: white; font-size: 15px; border-radius: 25px;")
        self.del_button.clicked.connect(self.delete_game)

        self.clear_button = QtWidgets.QPushButton("Очистить весь список", self)
        self.clear_button.setGeometry(170, 570, 260, 40)
        self.clear_button.setStyleSheet("background-color: #888888; color: white; border-radius: 20px;")
        self.clear_button.clicked.connect(self.clear_all_games)

    def create_list(self):
        self.game_list = QtWidgets.QListWidget(self)
        self.game_list.setGeometry(50, 230, 500, 250)
        self.game_list.setStyleSheet("""
            background-color: #3a3a4e;
            color: #ffaa66;
            font-size: 14px;
            border: 2px solid #ffaa66;
            border-radius: 15px;
            padding: 10px;
        """)

    def add_new_game(self):
        game_name = self.name_field.text().strip()
        if game_name == "":
            QtWidgets.QMessageBox.warning(self, "Ошибка!", "Надо написать название игры!")
            return
        game_genre = self.genre_box.currentText()
        game_status = self.status_box.currentText()
        full_info = game_name + " | " + game_genre + " | " + game_status
        self.game_list.addItem(full_info)
        self.name_field.clear()

    def delete_game(self):
        selected_row = self.game_list.currentRow()

        if selected_row >= 0:
            self.game_list.takeItem(selected_row)
        else:
            QtWidgets.QMessageBox.warning(self, "Ошибка!", "Сначала выбери игру которую хочешь удалить!")

            def clear_all_games(self):
                if self.game_list.count() > 0:
                    answer = QtWidgets.QMessageBox.question(
                        self,
                        "Подтверждение",
                        "Точно удалить ВСЕ игры из списка?",
                        QtWidgets.QMessageBox.Yes | QtWidgets.QMessageBox.No
                    )

                    if answer == QtWidgets.QMessageBox.Yes:
                        self.game_list.clear()
                else:
                    QtWidgets.QMessageBox.information(self, "Информация", "Список и так пустой!")

        if name == "__main__":
            app = QtWidgets.QApplication(sys.argv)
            window = MyGameApp()
            window.show()
            sys.exit(app.exec_())