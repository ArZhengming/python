import sys,os
from PySide6.QtWidgets import (QApplication,QMenuBar,QPlainTextEdit,
                                QVBoxLayout,QWidget,QFileDialog,QMessageBox)
                                
class MyWindow(QWidget):
    def __init__(self,parent=None):
        super().__init__(parent)
        self.setWindowTitle("QMenuBar应用实例")
        self.setupUi()

    def setupUi(self):
        self.menuBar=QMenuBar()
        self.plainText=QPlainTextEdit()
        vlayout=QVBoxLayout(self)
        vlayout.addWidget(self.menuBar)
        vlayout.addWidget(self.plainText)

        self.fileMenu=self.menuBar.addMenu("文件(&F)")
        self.editMenu=self.menuBar.addMenu("编辑(&E)")
        self.menuBar.addSeparator()
        self.actNew=self.fileMenu.addAction("新建(&N)")
        self.actOpen=self.fileMenu.addAction("打开(&O)")
        self.actQuit=self.fileMenu.addAction("退出(&Q)")

        self.menuBar.triggered.connect(self.action_triggered)

    def action_triggered(self,action):
        if action==self.actNew:
            self.plainText.clear()
        elif action==self.actOpen:
            filename,filter=QFileDialog.getOpenFileName(self,"打开","d:\\","文本文件(*.txt)")
            try:
                fp=open(filename,"r",encoding="UTF-8")
                string=fp.readlines()
                self.plainText.clear()
                for i in string:
                    i=i.strip()
                    self.plainText.appendPlainText(i)
                fp.close()
            except:
                QMessageBox.critical(self,"打开文件失败","请选择合适的文件！")
        elif action==self.actQuit:
            self.close()

if __name__=="__main__":
    app=QApplication(sys.argv)
    window=MyWindow()
    window.show()
    sys.exit(app.exec())