import PyQt5
from PyQt5 import QtWidgets 
from PyQt5.QtWidgets import QApplication, QMainWindow 
import sys 

class Window (QMainWindow): 
    def __init__(self): 
        super(Window, self).__init__() 
        self.setWindowTitle("ООП-стиль создания окна") 
        self.setGeometry(300, 250, 350, 200) 
        self.main_text = QtWidgets.QLabel(self) 
        self.main_text.setText("Привет, мир!") 
        self.main_text.move(100, 50) 
        self.main_text.adjustSize()
        self.btn = QtWidgets.QPushButton(self) 
        self.btn.move(70, 120) 
        self.btn.setText("Изменить надпись") 
        self.btn.setFixedWidth(200) 
        self.btn.clicked.connect(self.change_label) 
        self.new_text = QtWidgets.QLabel(self) 
        self.btn = QtWidgets.QPushButton(self) 
        self.btn.move(70, 160) 
        self.btn.setText("Закрыть окно") 
        self.btn.setFixedWidth(200) 
        self.btn.clicked.connect(QtWidgets.qApp.quit)
        
    def change_label(self): 
        self.main_text.setText("Новая надпись") 
        self.main_text.move(100, 50) 
        self.main_text.adjustSize() 

def application(): 
    app = QApplication(sys.argv) 
    window = Window() 
    window.show() 
    sys.exit(app.exec_()) 
if __name__ =="__main__": 
    application()