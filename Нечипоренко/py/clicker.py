import PyQt5
from PyQt5 import QtWidgets 
from PyQt5.QtWidgets import QApplication, QMainWindow 
import traceback
import sys 

number = 0

class Window (QMainWindow): 
    def __init__(self):
        sys.excepthook = excepthook 
        super(Window, self).__init__() 
        self.setWindowTitle("Кликер") 
        self.setGeometry(300, 250, 350, 200) 
        self.main_text = QtWidgets.QLabel(self) 
        self.main_text.setText(f"Вы нажали {number} раз (раза)") 
        self.main_text.move(100, 50) 
        self.main_text.adjustSize()
        self.btn = QtWidgets.QPushButton(self) 
        self.btn.move(70, 120) 
        self.btn.setText("Клик!") 
        self.btn.setFixedWidth(200) 
        self.btn.clicked.connect(self.chislo_label) 
        self.new_text = QtWidgets.QLabel(self) 
        self.btn = QtWidgets.QPushButton(self) 
        self.btn.move(70, 160) 
        self.btn.setText("Закрыть окно") 
        self.btn.setFixedWidth(200) 
        self.btn.clicked.connect(QtWidgets.qApp.quit)
        
    def chislo_label(self): 
        global number
        number += 1
        self.main_text.setText(f"Вы нажали {number} раз (раза)") 
        self.main_text.move(100, 50) 
        self.main_text.adjustSize()

def excepthook(exc_type, exc_value, exc_tb): 
    tb = "".join(traceback.format_exception(exc_type, exc_value, exc_tb)) 
    print("Oбнаружена ошибка !:", tb)

def application(): 
    app = QApplication(sys.argv) 
    window = Window() 
    window.show() 
    sys.exit(app.exec_()) 
if __name__ =="__main__": 
    application()