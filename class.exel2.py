from PyQt5.QtWidgets import *
import sys
import openpyxl
import os

App = QApplication(sys.argv)

window = QWidget()
window.setWindowTitle("سیستم ثبت نام دانش آموز")

layout_1 = QVBoxLayout(window)
layout_2 = QHBoxLayout()
layout_3 = QHBoxLayout()
layout_4 = QHBoxLayout()
layout_5 = QHBoxLayout()
layout_6 = QHBoxLayout()

name = QLabel("نام :")
last_name = QLabel("نام خانوادگی :")
age = QLabel("سن:")
clas = QLabel("کلاس:")
num = QLabel("شماره:")

input_1 = QLineEdit()
input_2 = QLineEdit()
input_3 = QLineEdit()
input_4 = QLineEdit()
input_5 = QLineEdit()

btn = QPushButton("ثبت نام")

layout_2.addWidget(input_1)
layout_2.addWidget(name)
layout_1.addLayout(layout_2)

layout_3.addWidget(input_2)
layout_3.addWidget(last_name)
layout_1.addLayout(layout_3)

layout_4.addWidget(input_3)
layout_4.addWidget(age)
layout_1.addLayout(layout_4)

layout_5.addWidget(input_4)
layout_5.addWidget(clas)
layout_1.addLayout(layout_5)

layout_6.addWidget(input_5)
layout_6.addWidget(num)
layout_1.addLayout(layout_6)

layout_1.addWidget(btn)


def ok():

    text_1 = input_1.text()
    text_2 = input_2.text()
    text_3 = input_3.text()
    text_4 = input_4.text()
    text_5 = input_5.text()

    if os.path.exists("students.xlsx"):
        book = openpyxl.load_workbook("students.xlsx")
        sheet = book.active

    else:
        book = openpyxl.Workbook()
        sheet = book.active
        sheet.append(["نام", "نام خانوادگی", "سن", "کلاس", "شماره"])

    sheet.append([text_1, text_2, text_3, text_4, text_5])

    book.save("students.xlsx")

    print("کاربر با موفقیت ثبت نام شد")
    print(f"{text_1}, {text_2}, {text_3}, {text_4}, {text_5}")

    input_1.clear()
    input_2.clear()
    input_3.clear()
    input_4.clear()
    input_5.clear()


btn.clicked.connect(ok)

window.setLayout(layout_1)

window.show()

sys.exit(App.exec_())