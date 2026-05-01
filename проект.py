import sys
import sqlite3
from PyQt5.QtWidgets import *
from PyQt5.QtGui import *
from PyQt5.QtCore import *


class Window(QWidget):
    def __init__(self):
        super().__init__()
        self.initUI()

    def initUI(self):
        self.setWindowTitle("Проект QT")

        # основной layout
        mainLayout = QVBoxLayout(self)

        # layout для поисковой сторки
        self.search_Layout = QHBoxLayout()

        # кнопка для поиска информации
        self.search_btn = QPushButton(self)
        self.search_btn.clicked.connect(self.search_btnClicked)
        self.search_btn.setIcon(QIcon('search.png'))
        self.search_btn.setIconSize(QSize(20, 20))
        self.search_btn.setFixedSize(30, 30)

        # поле для поиского запроса
        self.search_request = QLineEdit(self)

        # добавление вышеперечисленного в основной layout
        self.search_Layout.addWidget(self.search_request)
        self.search_Layout.addWidget(self.search_btn)
        mainLayout.addLayout(self.search_Layout)

        # поле для вывода сооющения об ошибке
        self.error_search = QLabel(self)
        mainLayout.addWidget(self.error_search)

        # второй layout гавной страницы
        self.secondary_Layout = QHBoxLayout()
        mainLayout.addLayout(self.secondary_Layout)

        btns_Layout = QVBoxLayout()  # layout для кнопок
        self.secondary_Layout.addLayout(btns_Layout)

        # создание кнопки настроек
        self.options_btn = QPushButton(self)
        self.options_btn.clicked.connect(self.options_btnClicked)
        self.options_btn.setIcon(QIcon('options.png'))
        self.options_btn.setIconSize(QSize(20, 20))
        self.options_btn.setFixedSize(30, 30)
        btns_Layout.addWidget(self.options_btn)

        # создание кнопки для перехода в галерею
        self.gallery_btn = QPushButton(self)
        self.gallery_btn.setIcon(QIcon('gallery.png'))
        self.gallery_btn.clicked.connect(self.gallery_btnClicked)
        self.gallery_btn.setIconSize(QSize(20, 20))
        self.gallery_btn.setFixedSize(30, 30)
        btns_Layout.addWidget(self.gallery_btn)

        # создание кнопки для добавления своей картины в базу данных
        self.add_btn = QPushButton(self)
        self.add_btn.clicked.connect(self.add_new_btnClicked)
        self.add_btn.setIcon(QIcon('create.png'))
        self.add_btn.setIconSize(QSize(20, 20))
        self.add_btn.setFixedSize(30, 30)
        btns_Layout.addWidget(self.add_btn)

        # Layout для поля добавления картины
        self.add_new_Layout = QVBoxLayout()
        self.secondary_Layout.addLayout(self.add_new_Layout)

        # создание QTableView виджета для просмотра списка картин
        self.table = QTableWidget(self)
        self.secondary_Layout.addWidget(self.table)

        # подключение базы данных
        self.con = sqlite3.connect("pictures_db.db")
        self.cur = self.con.cursor()
        self.table.setColumnCount(6)
        self.table.setRowCount(0)

        self.result = self.cur.execute("""
            SELECT * FROM info
        """).fetchall()

        for i, row in enumerate(self.result):
            self.table.setRowCount(
                self.table.rowCount() + 1)
            for j, elem in enumerate(row):
                self.table.setItem(
                    i, j, QTableWidgetItem(str(elem)))

        header_labels = ['id картины', 'Название картины', 'Автор картины',
                         'Музей в котором хранится картина', 'Год создания картины', 'Имя файла с изображением']
        self.table.setHorizontalHeaderLabels(header_labels)

        # layout для кнопок в настройках
        self.options_btns_layout = QVBoxLayout()
        self.secondary_Layout.addLayout(self.options_btns_layout)

        # gridLayout
        self.grid = QGridLayout()
        self.secondary_Layout.addLayout(self.grid)

        # кнопка для возвращения на главный экран из настроек
        self.back_options_btn = QPushButton()
        self.back_options_btn.setIcon(QIcon('back to main window.png'))
        self.back_options_btn.setFixedSize(30, 30)
        self.back_options_btn.setIconSize(QSize(20, 20))
        self.options_btns_layout.addWidget(self.back_options_btn)
        self.back_options_btn.clicked.connect(
            self.back_to_main_window_btnClicked)
        self.back_options_btn.hide()

        # кнопка для возвращения на главный экран из add_new_Layout
        self.back_add_btn = QPushButton()
        self.back_add_btn.setIcon(QIcon('back to main window.png'))
        self.back_add_btn.setFixedSize(30, 30)
        self.back_add_btn.setIconSize(QSize(20, 20))
        self.add_new_Layout.addWidget(self.back_add_btn)
        self.back_add_btn.clicked.connect(
            self.back_to_main_window_btnClicked)
        self.back_add_btn.hide()

        # добавление кнопок в настройках
        self.sort_list = QLabel("Сортировать картины по:", self)
        self.options_btns_layout.addWidget(self.sort_list)
        self.sort_list.hide()

        # варианты сортировки
        self.sort_alphabetically_aut = QRadioButton(
            "Алфавиту (авторы картины)", self)
        self.options_btns_layout.addWidget(self.sort_alphabetically_aut)
        self.sort_alphabetically_aut.clicked.connect(self.sort_author)
        self.sort_alphabetically_aut.hide()

        self.sort_alphabetically_name = QRadioButton(
            "Алфавиту (название картины)", self)
        self.options_btns_layout.addWidget(self.sort_alphabetically_name)
        self.sort_alphabetically_name.clicked.connect(self.sort_title)
        self.sort_alphabetically_name.hide()

        self.sort_yaers_inc = QRadioButton(
            "Годам написания картины в порядке возрастания", self)
        self.options_btns_layout.addWidget(self.sort_yaers_inc)
        self.sort_yaers_inc.clicked.connect(self.sort_years_increase)
        self.sort_yaers_inc.hide()

        self.sort_years_red = QRadioButton(
            "Годам написания картины в порядке уменьшения", self)
        self.options_btns_layout.addWidget(self.sort_years_red)
        self.sort_years_red.clicked.connect(self.sort_years_reduce)
        self.sort_years_red.hide()

        # анкета для добавления своей картины
        self.add_title = QLabel("Название картины:", self)
        self.add_new_Layout.addWidget(self.add_title)
        self.add_title.hide()

        self.title_text = QLineEdit(self)
        self.title_text.hide()
        self.add_new_Layout.addWidget(self.title_text)

        self.add_autor = QLabel("Автор картины:", self)
        self.add_new_Layout.addWidget(self.add_autor)
        self.add_autor.hide()

        self.autor_text = QLineEdit(self)
        self.autor_text.hide()
        self.add_new_Layout.addWidget(self.autor_text)

        self.add_year = QLabel("Год создания картины:", self)
        self.add_new_Layout.addWidget(self.add_year)
        self.add_year.hide()

        self.year_text = QLineEdit(self)
        self.year_text.hide()
        self.add_new_Layout.addWidget(self.year_text)

        self.add_museum = QLabel("Музей в котором находится картина:", self)
        self.add_new_Layout.addWidget(self.add_museum)
        self.add_museum.hide()

        self.museum_text = QLineEdit(self)
        self.museum_text.hide()
        self.add_new_Layout.addWidget(self.museum_text)

        self.add_file = QLabel("Имя файла с изображением картины:", self)
        self.add_new_Layout.addWidget(self.add_file)
        self.add_file.hide()

        self.file_text = QLineEdit(self)
        self.file_text.hide()
        self.add_new_Layout.addWidget(self.file_text)

        self.add_to_base_btn = QPushButton("Добавить в базу данных", self)
        self.add_to_base_btn.clicked.connect(self.add_to_basebtnClicked)
        self.add_to_base_btn.hide()
        self.add_new_Layout.addWidget(self.add_to_base_btn)

        self.error_add = QLabel(self)
        self.add_new_Layout.addWidget(self.error_add)

        # галлерея
        self.gallery_Layout = QVBoxLayout()
        self.secondary_Layout.addLayout(self.gallery_Layout)

        self.back_gall_btn = QPushButton()
        self.back_gall_btn.setIcon(QIcon('back to main window.png'))
        self.back_gall_btn.clicked.connect(self.back_to_main_window_btnClicked)
        self.back_gall_btn.setFixedSize(30, 30)
        self.back_gall_btn.setIconSize(QSize(20, 20))
        self.gallery_Layout.addWidget(self.back_gall_btn)

        self.picture_list = QComboBox(self)
        self.pic = self.cur.execute("""
            SELECT title FROM info
            """).fetchall()
        self.a = []
        for i in self.pic:
            self.a.append(*i)
        self.picture_list.addItems(self.a)
        self.picture_list.hide()
        self.gallery_Layout.addWidget(self.picture_list)

        self.current_picture = self.picture_list.currentText()
        self.curr = self.cur.execute("""
            SELECT file FROM info
                WHERE title= ?
            """, (self.current_picture,)).fetchall()

        self.picture = self.cur.execute("""
            SELECT file_name FROM files
            WHERE  id= ?
            """, (self.curr[0])).fetchall()
        self.area = QScrollArea(self)
        self.picture_list.currentIndexChanged.connect(self.change_img)
        self.lbl = QLabel(self)
        pixmap = QPixmap(*self.picture[0])
        self.area.setWidget(self.lbl)
        self.lbl.setPixmap(pixmap)
        self.area.setWidgetResizable(True)
        self.secondary_Layout.addWidget(self.area)

        self.area.hide()
        self.back_gall_btn.hide()

    def change_img(self):
        self.current_picture = self.picture_list.currentText()
        self.curr = self.cur.execute("""
            SELECT file FROM info
                WHERE title= ?
            """, (self.current_picture,)).fetchall()

        self.picture = self.cur.execute("""
            SELECT file_name FROM files
            WHERE  id= ?
            """, (self.curr[0])).fetchall()

        self.npixmap = QPixmap(*self.picture[0])
        self.lbl.setPixmap(self.npixmap)

    def gallery_btnClicked(self):  # функция для перехода в галлерею
        self.back_to_main_window_btnClicked()

        self.search_btn.hide()
        self.picture_list.show()
        self.search_request.hide()
        self.table.hide()
        self.area.show()
        self.error_search.hide()
        self.back_gall_btn.show()

    def search_btnClicked(self):  # функция поиска в базе данных
        self.search_text = self.search_request.text()

        self.result_search = self.cur.execute("""

            SELECT * FROM info
            WHERE author= ? OR title= ? OR museum= ? OR year= ?
            """, (self.search_text, self.search_text, self.search_text, self.search_text)).fetchall()

        if len(self.result_search):
            self.table.clear()
            self.table.setRowCount(0)
            for i, row in enumerate(self.result_search):
                self.table.setRowCount(
                    self.table.rowCount() + 1)
                for j, elem in enumerate(row):
                    self.table.setItem(
                        i, j, QTableWidgetItem(str(elem)))
        else:
            self.error_search.setText("Ничего не найдено.")

    def options_btnClicked(self):  # функция для кнопки настроек
        self.back_to_main_window_btnClicked()

        self.search_btn.hide()
        self.search_request.hide()
        self.table.hide()
        self.back_options_btn.show()
        self.sort_list.show()
        self.sort_alphabetically_aut.show()
        self.sort_alphabetically_name.show()
        self.sort_yaers_inc.show()
        self.sort_years_red.show()
        self.error_search.hide()

    # функция для возвращения из настроек

    def back_to_main_window_btnClicked(self):
        self.search_btn.show()
        self.picture_list.hide()
        self.error_search.show()
        self.search_request.show()
        self.table.show()
        self.back_options_btn.hide()
        self.sort_list.hide()
        self.sort_alphabetically_aut.hide()
        self.sort_alphabetically_name.hide()
        self.sort_yaers_inc.hide()
        self.sort_years_red.hide()
        self.area.hide()
        self.back_gall_btn.hide()

        self.add_title.hide()
        self.title_text.hide()
        self.add_autor.hide()
        self.autor_text.hide()
        self.add_year.hide()
        self.year_text.hide()
        self.add_museum.hide()
        self.museum_text.hide()
        self.add_to_base_btn.hide()
        self.back_add_btn.hide()
        self.add_file.hide()
        self.file_text.hide()

    def add_new_btnClicked(self):  # функция для кнопки поля добавить своё
        self.back_to_main_window_btnClicked()

        self.table.hide()
        self.add_file.show()
        self.file_text.show()
        self.search_request.hide()
        self.search_btn.hide()
        self.back_add_btn.show()
        self.add_title.show()
        self.title_text.show()
        self.add_autor.show()
        self.autor_text.show()
        self.add_year.show()
        self.year_text.show()
        self.add_museum.show()
        self.museum_text.show()
        self.add_to_base_btn.show()

    # функция добавляющая новую картину в базу данных
    def add_to_basebtnClicked(self):
        self.author_add = self.autor_text.text()
        self.title_add = self.title_text.text()
        self.museum_add = self.museum_text.text()
        self.year_add = self.year_text.text()
        self.file_add = self.file_text.text()

        self.add_file_id = self.cur.execute("""
                   INSERT INTO files(file_name) VALUES(?)
                   """, (self.file_add,)).fetchall()

        self.file_id = self.cur.execute("""
                    SELECT id FROM files
                    WHERE file_name= ?
                    """, (self.file_add,)).fetchall()

        self.add = self.cur.execute("""
                    INSERT INTO info(title, author, museum, year, file) VALUES(?, ?, ?, ?, ?)
             """, (self.author_add, self.title_add, self.museum_add, self.year_add, self.file_add),).fetchall()

        self.con.commit()

        self.res_new = self.cur.execute("""
            SELECT * FROM info
            """)

        self.table.clear()
        self.table.setRowCount(0)

        for i, row in enumerate(self.res_new):
            self.table.setRowCount(
                self.table.rowCount() + 1)
            for j, elem in enumerate(row):
                self.table.setItem(
                    i, j, QTableWidgetItem(str(elem)))

    def sort_years_increase(self):  # сотировка по годам в порядке увеличчения
        self.sort_years_increase = self.cur.execute("""
            SELECT * FROM info ORDER BY year DESC
            """).fetchall()
        self.table.clear()
        self.table.setRowCount(0)
        for i, row in enumerate(self.sort_years_increase):
            self.table.setRowCount(
                self.table.rowCount() + 1)
            for j, elem in enumerate(row):
                self.table.setItem(
                    i, j, QTableWidgetItem(str(elem)))

    def sort_years_reduce(self):  # сотировка по годам в порядке уменьшения
        self.sort_years_reduce = self.cur.execute("""
            SELECT * FROM info ORDER BY year 
            """).fetchall()
        self.table.clear()
        self.table.setRowCount(0)
        for i, row in enumerate(self.sort_years_reduce):
            self.table.setRowCount(
                self.table.rowCount() + 1)
            for j, elem in enumerate(row):
                self.table.setItem(
                    i, j, QTableWidgetItem(str(elem)))

    def sort_title(self):  # сотировка по названию картин
        self.sort_title = self.cur.execute("""
            SELECT * FROM info ORDER BY title 
            """).fetchall()
        self.table.clear()
        self.table.setRowCount(0)
        for i, row in enumerate(self.sort_title):
            self.table.setRowCount(
                self.table.rowCount() + 1)
            for j, elem in enumerate(row):
                self.table.setItem(
                    i, j, QTableWidgetItem(str(elem)))

    def sort_author(self):  # сотировка по авторам
        self.sort_author = self.cur.execute("""
            SELECT * FROM info ORDER BY author
            """).fetchall()
        self.table.clear()
        self.table.setRowCount(0)
        for i, row in enumerate(self.sort_author):
            self.table.setRowCount(
                self.table.rowCount() + 1)
            for j, elem in enumerate(row):
                self.table.setItem(
                    i, j, QTableWidgetItem(str(elem)))


app = QApplication([])
w = Window()
w.show()
app.exec()
